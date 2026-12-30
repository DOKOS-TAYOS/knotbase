"""Deterministic scenario probes for the *documented* public instruction contracts.

These tests exercise real published CSV routing and explicit, synthetic workflow
states. They are not a language-model agent, a CV generator, a web researcher,
or proof of independent ChatGPT runtime behavior.
"""
from __future__ import annotations

import csv
import re
import unittest
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AI = ROOT / "info_for_ai"
MODIFIERS = {"#SHORT", "#MEDIUM", "#LONG"}


class RoutingError(ValueError):
    """The public router is required to stop for this input."""


@dataclass(frozen=True)
class Decision:
    command: str
    modifier: str | None
    argument: str
    domain: str | None
    module: str | None
    mode: str


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def recognition_token(token: str) -> str:
    """Ignore exactly one escape prefix for compact-token recognition only."""
    if token.startswith(("/#", "\\#")):
        return token[1:]
    return token


def resolve_command(message: str) -> Decision:
    """Resolve a compact command from the *real* registry; never infer semantics."""
    text = message.strip()
    if not text:
        raise RoutingError("Empty input")
    parts = text.split(maxsplit=1)
    modifier = None
    if recognition_token(parts[0]).upper() in MODIFIERS:
        modifier = recognition_token(parts[0]).upper()
        if len(parts) != 2:
            raise RoutingError("Missing content after length modifier")
        text = parts[1]
        parts = text.split(maxsplit=1)
        if recognition_token(parts[0]).upper() in MODIFIERS:
            raise RoutingError("Conflicting length modifiers")
    token = recognition_token(parts[0])
    if not re.fullmatch(r"#[A-Za-z][A-Za-z0-9_]*", token):
        raise RoutingError("Not a compact-command invocation")
    name = token.upper()
    lookup = {row["command"].upper(): int(row["line"]) for row in read_csv(AI / "comandos_lookup.csv")}
    if name not in lookup:
        raise RoutingError("Unregistered command: do not infer a meaning")
    registry = read_csv(AI / "comandos.csv")
    location = lookup[name] - 2
    if location < 0 or location >= len(registry):
        raise RoutingError("Invalid registry lookup")
    row = registry[location]
    if row["command"].upper() != name:
        raise RoutingError("Registry and lookup inconsistent")
    argument = parts[1].strip() if len(parts) == 2 else ""
    required_args = [item.strip() for item in row["arguments"].split(";") if item.strip() and not item.strip().endswith("?")]
    if row["mode"] in ("route", "maintenance") and required_args:
        supplied = argument.split(";", len(required_args) - 1)
        if len(supplied) < len(required_args) or any(not part.strip() for part in supplied):
            raise RoutingError("Missing required arguments: " + row["usage"])
    if row["mode"] == "help":
        return Decision(name, modifier, argument, None, None, "help")
    if row["mode"] == "maintenance":
        if row["domains"]:
            raise RoutingError("Maintenance may not declare routed domains")
        core = ROOT / "maintenance_for_ai/00_core.md"
        maintenance_index = ROOT / "maintenance_for_ai/indice_mantenimiento.csv"
        if not core.is_file() or not maintenance_index.is_file():
            raise RoutingError("Maintenance infrastructure missing")
        valid = {item["ruta"] for item in read_csv(maintenance_index)}
        modules = [module.strip() for module in row["modules"].split(";") if module.strip()]
        for module in modules:
            if (module.removeprefix("maintenance_for_ai/") not in valid
                    or not (ROOT / module).is_file()):
                raise RoutingError("Missing maintenance route target: " + module)
        return Decision(name, modifier, argument, None, "; ".join(modules), "maintenance")
    if row["mode"] != "route":
        raise RoutingError("Unsupported mode")
    domains = {entry["dominio"]: entry for entry in read_csv(AI / "indice_dominios.csv")}
    domain = row["domains"]
    requested_domains = [item.strip() for item in domain.split(";") if item.strip()]
    if not requested_domains or any(item not in domains for item in requested_domains):
        raise RoutingError("Domain unavailable in public index")
    entry = domains[requested_domains[0]]
    modules = [module.strip() for module in row["modules"].split(";") if module.strip()]
    if name == "#PROMPT":
        args = argument.split(";", 1)
        if len(args) != 2 or args[0].strip().lower() not in ("codex", "chat") or not args[1].strip():
            raise RoutingError("Invalid prompt target or empty request: " + row["usage"])
        modules = ["prompting/01_codex_prompt_generation.md" if args[0].strip().lower() == "codex" else "prompting/02_chat_prompt_generation.md"]
    for declared_domain in requested_domains:
        for relative in (domains[declared_domain]["core"], domains[declared_domain]["indice"]):
            if relative and not (AI / relative).is_file():
                raise RoutingError("Missing route target: " + relative)
    for relative in modules:
        if not (AI / relative).is_file():
            raise RoutingError("Missing route target: " + relative)
    return Decision(name, modifier, argument, domain, "; ".join(modules), "route")


def next_cv_phase(phase: str, message: str, *, same_application: bool) -> str:
    """Conservative synthetic approval gate, not a generated CV."""
    if phase != "strategy" or not same_application:
        return phase
    return "materialization" if message.strip().lower() == "ok" else phase


def cv_edit_policy(*, existing_cv: bool, material_target_change: bool) -> str:
    """The classification is supplied by the scenario, not inferred from natural language."""
    if not existing_cv:
        return "need_existing_cv"
    return "strategy_approval" if material_target_change else "local_edit"


def blog_units(*, has_latex_assets: bool, wants_images: bool,
               wants_distribution: bool) -> tuple[str, ...]:
    phases = ["1", "2", "3", "4"]
    if has_latex_assets:
        phases.append("5")
    if wants_images:
        phases.extend(("6A", "6B"))
    if wants_distribution:
        phases.append("7")
    return tuple(phases)


def next_blog_phase(current: str, message: str, *, units: tuple[str, ...],
                    same_article: bool, image_plan_approved: bool = False) -> str:
    """One-next-unit probe; 6B is inaccessible before an approved 6A."""
    if not same_article or message.strip().lower() != "ok":
        return current
    if current not in units:
        raise RoutingError("Invalid active blog unit")
    index = units.index(current)
    if index + 1 >= len(units):
        return current
    if current == "6A" and not image_plan_approved:
        return current
    return units[index + 1]


class PublicRouterScenarioTests(unittest.TestCase):
    def test_resolves_actual_registered_command_destinations(self) -> None:
        examples = (
            ("#CV Oferta ficticia de ingeniería", "#CV", "professional_documents/01_crear_cv.md"),
            ("#CVEDIT Ajusta el enlace de un CV ficticio", "#CVEDIT", "professional_documents/02_reajustar_cv.md"),
            ("#BLOG Ejemplo didáctico sobre una estructura de datos", "#BLOG", "blog_writing/04_flujo_iterativo_de_generacion.md"),
        )
        for message, command, module in examples:
            with self.subTest(command=command):
                decision = resolve_command(message)
                self.assertEqual(decision.command, command)
                self.assertEqual(decision.module, module)
                self.assertTrue((AI / module).is_file())

    def test_interaction_commands_use_existing_bilingual_public_modules(self) -> None:
        workflows = {
            "#MAIL": ("02_correo_personal.md", "02_personal_email.md", "03_correo_empresa.md", "03_company_email.md"),
            "#LINKEDIN": ("01_linkedin.md", "01_linkedin.md"),
            "#CONTACT": ("04_primer_contacto.md", "04_first_contact.md"),
            "#DELIVER": ("05_envio_compromiso.md", "05_project_delivery.md"),
            "#REC": ("06_carta_recomendacion.md", "06_recommendation_letter.md"),
        }
        for command, filenames in workflows.items():
            with self.subTest(command=command):
                resolution = resolve_command(command + " Synthetic drafting context")
                self.assertEqual(resolution.domain, "interactions")
                self.assertEqual(resolution.module, "")  # chosen by the index and recipient language
                with self.assertRaises(RoutingError):
                    resolve_command(command)
                for index, filename in enumerate(filenames):
                    language = "es" if index % 2 == 0 else "en"
                    self.assertTrue((AI / "interactions" / language / filename).is_file())

    def test_code_and_paper_review_commands_use_published_source(self) -> None:
        command_domains = {
            "#IDENT": ("code", "code/01_repository_identity.md"),
            "#ASSESS": ("code", "code/02_preliminary_assessment.md"),
            "#REV": ("papers; code", "papers/01_peer_review_response.md"),
            "#COM": ("papers", "papers/01_peer_review_response.md"),
            "#DIFF": ("papers", "papers/01_peer_review_response.md"),
            "#RESP": ("papers", "papers/01_peer_review_response.md"),
            "#RESUB": ("papers; code", "papers/01_peer_review_response.md"),
        }
        for command, (expected_domain, module) in command_domains.items():
            with self.subTest(command=command):
                result = resolve_command(command + " synthetic repository; synthetic code repository; synthetic submitted commit; synthetic review comments")
                self.assertEqual(result.domain, expected_domain)
                self.assertEqual(result.module, module)
                self.assertTrue((AI / module).is_file())
                with self.assertRaises(RoutingError):
                    resolve_command(command)
        papers = {entry["dominio"]: entry for entry in read_csv(AI / "indice_dominios.csv")}["papers"]
        self.assertEqual(papers["core"], "")
        for module in ("assessment.md", "visual_diff.md", "response_letter.md", "readiness.md"):
            self.assertTrue((AI / "papers" / "peer_review" / module).is_file())

    def test_local_code_workflows_remain_scoped_to_published_modules(self) -> None:
        cases = {
            "#INIT": "code/01_repository_identity.md",
            "#REPRO": "code/14_failure_reproduction.md",
            "#REFAC": "code/05_readable_refactoring.md",
            "#DOC": "code/07_documentation_update.md",
            "#READY": "code/08_integration_preparation.md",
        }
        for command, module in cases.items():
            with self.subTest(command=command):
                result = resolve_command(command + " synthetic repository; bounded objective")
                self.assertEqual(result.command, command)
                self.assertEqual(result.domain, "code")
                self.assertEqual(result.module, module)
                self.assertTrue((AI / module).is_file())
                with self.assertRaises(RoutingError):
                    resolve_command(command)

    def test_code_audit_and_journal_routes(self) -> None:
        expected = {
            "#BUG": ("code; github", "code/03_bug_audit.md"),
            "#OPT": ("code; github", "code/09_performance_audit.md"),
            "#DEAD": ("code; github", "code/04_dead_code_audit.md"),
            "#TEST": ("code; github", "code/13_test_suite_audit.md"),
            "#FIX": ("code; github", "code/10_apply_findings.md"),
            "#CYCLE": ("code", "code/06_cyclic_agent_workflow.md"),
            "#REFACT": ("code; github", "code/12_refactoring_audit.md"),
            "#JOURNAL": ("papers", "papers/03_journal_selection.md"),
            "#PAPERFIT": ("papers", "papers/04_journal_targeted_review.md"),
        }
        rows = {row["command"]: row for row in read_csv(AI / "comandos.csv")}
        for name, (domains, module) in expected.items():
            with self.subTest(command=name):
                choice = resolve_command(name + " sample repository; sample context")
                self.assertEqual(choice.command, name)
                self.assertEqual(choice.domain, domains)
                self.assertEqual(choice.module, module)
                self.assertTrue((AI / module).is_file())
                if name != "#JOURNAL":
                    with self.assertRaises(RoutingError):
                        resolve_command(name)
        self.assertEqual(rows["#CYCLE"]["effect"], "local-write")
        self.assertEqual(rows["#PAPERFIT"]["arguments"], "repo; journal")
        self.assertEqual(rows["#JOURNAL"]["arguments"], "input...?")
        self.assertEqual(resolve_command("#JOURNAL").module, "papers/03_journal_selection.md")
        for support in ("code/shared_intensive_audit.md",
                        "code/shared_codex_remediation_loop.md",
                        "papers/paperfit_execution.md"):
            self.assertTrue((AI / support).is_file())

    def test_scoped_github_command_destinations(self) -> None:
        cases = {
            "#PR": ("github", "github/06_pull_request_review.md"),
            "#ISSUE": ("code; github", "github/08_issue_implementation.md; code/08_integration_preparation.md; github/01_integration_and_publication.md; github/05_failed_ci_runs_review.md"),
            "#SYNC": ("github", "github/01_integration_and_publication.md"),
            "#RELEASE": ("code; github", "code/11_release_preparation.md; code/08_integration_preparation.md; github/01_integration_and_publication.md; github/05_failed_ci_runs_review.md; github/07_release_publication.md"),
            "#BITACORA": ("github", "github/10_research_logbook.md"),
            "#SHIP": ("code; github", "code/08_integration_preparation.md; github/01_integration_and_publication.md"),
        }
        for command, (domains, modules) in cases.items():
            with self.subTest(command=command):
                decision = resolve_command(command + " example/repository; sample context")
                self.assertEqual(decision.command, command)
                self.assertEqual(decision.domain, domains)
                self.assertEqual(decision.module, modules)
                for module in modules.split("; "):
                    self.assertTrue((AI / module).is_file())
                if command in ("#PR", "#ISSUE", "#BITACORA"):
                    with self.assertRaises(RoutingError):
                        resolve_command(command + " example/repository")
                with self.assertRaises(RoutingError):
                    resolve_command(command)
        for command in ("#SYNC", "#RELEASE", "#SHIP"):
            self.assertEqual(resolve_command(command + " example/repository").command, command)
        issue = (AI / "github/08_issue_implementation.md").read_text(encoding="utf-8")
        release = (AI / "code/11_release_preparation.md").read_text(encoding="utf-8")
        self.assertIn("Do not load", issue)
        self.assertIn("Do not load", release)

    def test_education_command_modules(self) -> None:
        cases = {
            "#EXPL": "education/01_explicaciones.md",
            "#NOTES": "education/02_contenido_formativo.md",
            "#VIDEO": "education/video_youtube.md",
            "#CLASS": "education/03_preparacion_clases.md",
            "#TFG": "education/04_propuestas_tfg_tfm.md",
            "#TFM": "education/04_propuestas_tfg_tfm.md",
        }
        for command, expected in cases.items():
            with self.subTest(command=command):
                result = resolve_command(command + " Synthetic mathematical topic")
                self.assertEqual(result.domain, "education")
                self.assertEqual(result.module, expected)
                self.assertTrue((AI / expected).is_file())
                with self.assertRaises(RoutingError):
                    resolve_command(command)

    def test_modifiers_and_multiline_argument_survive(self) -> None:
        with self.assertRaises(RoutingError):
            resolve_command("#LONG #SHORT #BLOG Un tema de prueba")
        result = resolve_command("#LONG #BLOG Un tema de prueba; nivel introductorio\nSin imágenes")
        self.assertEqual(result.modifier, "#LONG")
        self.assertIn("; nivel introductorio\nSin imágenes", result.argument)
        self.assertEqual(resolve_command("#medium #cv Contexto ficticio").modifier, "#MEDIUM")

    def test_escaped_commands_and_modifiers_preserve_arguments(self) -> None:
        argument = r"repo; /#literal; \#literal"
        for modifier_prefix in ("", "/", "\\"):
            for command_prefix in ("", "/", "\\"):
                with self.subTest(modifier_prefix=modifier_prefix, command_prefix=command_prefix):
                    message = f"{modifier_prefix}#LoNg {command_prefix}#BUG {argument}"
                    result = resolve_command(message)
                    self.assertEqual(result.command, "#BUG")
                    self.assertEqual(result.modifier, "#LONG")
                    self.assertEqual(result.argument, argument)
        for prefix in ("/", "\\"):
            self.assertEqual(resolve_command(prefix + "#HELP").command, "#HELP")
            with self.assertRaises(RoutingError):
                resolve_command("#SHORT " + prefix + "#LONG #HELP")
            with self.assertRaises(RoutingError):
                resolve_command(prefix + "#NOAH")
            with self.assertRaises(RoutingError):
                resolve_command(prefix + "#SHORT")
        for invalid in ("//#HELP", r"\\#HELP", r"/\#HELP"):
            with self.assertRaises(RoutingError):
                resolve_command(invalid)

    def test_conflicting_modifiers_and_missing_arguments_stop(self) -> None:
        inputs = ("#LONG #SHORT #CV Oferta", "#SHORT", "#CV", "#CVEDIT", "#BLOG")
        for message in inputs:
            with self.subTest(message=message), self.assertRaises(RoutingError):
                resolve_command(message)

    def test_unknown_commands_are_not_guessed(self) -> None:
        for message in ("#NOAH", "#UNREGISTERED Do something"):
            with self.subTest(message=message), self.assertRaisesRegex(RoutingError, "Unregistered"):
                resolve_command(message)

    def test_owner_commands_route_without_granting_authorization(self) -> None:
        entries = {
            "#DEP": ("route", "github"),
            "#SEC Whatever": ("route", "github"),
            "#TRIAGE": ("route", "github"),
            "#BIO A public conference": ("route", "info_user"),
            "#ME My verified publications": ("route", "info_user"),
            "#PAPSYNC": ("maintenance", None),
            "#CVSYNC Synthetic evidence": ("maintenance", None),
            "#REPOSYNC": ("maintenance", None),
            "#KBCHK": ("maintenance", None),
        }
        for prompt, expected in entries.items():
            with self.subTest(prompt=prompt):
                decision = resolve_command(prompt)
                self.assertEqual((decision.mode, decision.domain), expected)
        with self.assertRaisesRegex(RoutingError, "Missing required arguments"):
            resolve_command("#CVSYNC")
        configuration = read_csv(ROOT / "config/instance.csv")
        self.assertFalse(dict((row["key"], row["value"]) for row in configuration)["instance_repository"])
        router = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Never write owner-specific configuration", router)

    def test_prompt_target_and_required_separator(self) -> None:
        self.assertEqual(resolve_command("#PROMPT Chat; Explain an array").module, "prompting/02_chat_prompt_generation.md")
        self.assertEqual(resolve_command("#PROMPT Codex; Add a small unittest").module, "prompting/01_codex_prompt_generation.md")
        for invalid in ("#PROMPT Chat", "#PROMPT Unknown; do this", "#PROMPT Codex;   "):
            with self.subTest(invalid=invalid), self.assertRaises(RoutingError):
                resolve_command(invalid)

    def test_sota_uses_both_indexed_modules(self) -> None:
        paths = resolve_command("#SOTA Data compression algorithms").module.split("; ")
        self.assertEqual(paths, ["research/01_deep_research.md", "research/07_state_of_the_art.md"])
        for path in paths:
            self.assertTrue((AI / path).is_file())

    def test_help_is_read_only_without_domain_load(self) -> None:
        for message in ("#HELP", "#HELP CAREER"):
            result = resolve_command(message)
            self.assertEqual(result.mode, "help")
            self.assertIsNone(result.domain)
            self.assertIsNone(result.module)

    def test_cv_first_turn_requires_approval(self) -> None:
        cv = (AI / "professional_documents/01_crear_cv.md").read_text(encoding="utf-8")
        self.assertIn("no generes DOCX/PDF antes del OK explícito", cv)
        self.assertIn("no cargues `standard_cv_rendering.md`", cv)
        self.assertEqual(next_cv_phase("strategy", "Por favor, cambia la sección", same_application=True), "strategy")
        self.assertEqual(next_cv_phase("strategy", "ok", same_application=False), "strategy")
        self.assertEqual(next_cv_phase("strategy", "OK", same_application=True), "materialization")

    def test_cvedit_local_change_does_not_require_new_strategy(self) -> None:
        self.assertEqual(cv_edit_policy(existing_cv=False, material_target_change=False), "need_existing_cv")
        self.assertEqual(cv_edit_policy(existing_cv=True, material_target_change=False), "local_edit")
        self.assertEqual(cv_edit_policy(existing_cv=True, material_target_change=True), "strategy_approval")
        module = (AI / "professional_documents/02_reajustar_cv.md").read_text(encoding="utf-8")
        self.assertIn("Los cambios locales pueden ejecutarse directamente", module)
        self.assertIn("espera un OK explícito", module)

    def test_blog_short_path_has_no_phantom_phases(self) -> None:
        units = blog_units(has_latex_assets=False, wants_images=False, wants_distribution=True)
        self.assertEqual(units, ("1", "2", "3", "4", "7"))
        current = "1"
        for expected in units[1:]:
            current = next_blog_phase(current, " OK ", units=units, same_article=True)
            self.assertEqual(current, expected)
        self.assertEqual(next_blog_phase("7", "OK", units=units, same_article=True), "7")

    def test_blog_visual_plan_requires_explicit_acceptance(self) -> None:
        units = blog_units(has_latex_assets=True, wants_images=True, wants_distribution=True)
        self.assertEqual(units, ("1", "2", "3", "4", "5", "6A", "6B", "7"))
        self.assertEqual(next_blog_phase("4", "ok", units=units, same_article=True), "5")
        self.assertEqual(next_blog_phase("5", "ok", units=units, same_article=True), "6A")
        self.assertEqual(next_blog_phase("6A", "ok", units=units, same_article=True), "6A")
        self.assertEqual(
            next_blog_phase("6A", "ok", units=units, same_article=True, image_plan_approved=True),
            "6B",
        )
        self.assertEqual(next_blog_phase("6B", "ok", units=units, same_article=True), "7")

    def test_blog_corrections_or_new_tasks_do_not_advance(self) -> None:
        units = blog_units(has_latex_assets=False, wants_images=True, wants_distribution=True)
        for message, same_article in (("Cambiar el título", True), ("Ok, añade fuentes", True), ("ok", False)):
            self.assertEqual(next_blog_phase("2", message, units=units, same_article=same_article), "2")

    def test_documented_blog_phase_gates_exist(self) -> None:
        module = (AI / "blog_writing/04_flujo_iterativo_de_generacion.md").read_text(encoding="utf-8")
        continuation = (AI / "iterative_continuation.md").read_text(encoding="utf-8")
        for expected in ("../iterative_continuation.md", "6A. Planificación visual", "6B. Generación visual", "Fase 7. Distribución"):
            self.assertIn(expected, module)
        self.assertIn("next pending unit", continuation)


if __name__ == "__main__":
    unittest.main()
