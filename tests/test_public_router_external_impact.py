"""Check lightweight external-impact CSV contracts."""

import csv
import unittest
from pathlib import Path
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1] / "info_for_ai" / "info_user"
LEVELS = {"incidental", "contextual", "sustantiva", "metodologica",
          "fundamental", "no_determinable"}


EXPECTED_HEADERS = {
    "citas_papers.csv": "paper_que_cita,autores,año,tipo_obra,papers_mios_citados,identificador,fuentes,url_fuente_principal,estado_verificacion,fecha_verificacion,notas,influencia",
    "citas_por_paper.csv": "paper_mio,arxiv_id,doi_publicacion,numero_citas,papers_que_lo_citan",
    "reutilizaciones_software.csv": "obra_externa,autor_o_entidad,año,tipo,trabajo_propio,influencia,estado_verificacion,url_fuente,fecha_verificacion,notas",
    "reutilizaciones_cientificas.csv": "obra_externa,autor_o_entidad,año,tipo,trabajo_propio,influencia,estado_verificacion,url_fuente,fecha_verificacion,notas",
    "menciones_externas.csv": "obra_externa,autor_o_entidad,año,tipo,trabajo_propio,influencia,estado_verificacion,url_fuente,fecha_verificacion,notas",
    "feedback_externo.csv": "trabajo_propio,obra_externa,valoracion,observacion,estado,url_fuente,fecha_verificacion,notas",
}


def read_rows(filename: str) -> list[dict[str, str]]:
    with (BASE / filename).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        rows = list(reader)
        if any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError(f"{filename}: incorrect number of columns")
        return rows


class ExternalImpactTests(unittest.TestCase):
    def test_external_impact_headers_and_routes(self) -> None:
        for filename, header in EXPECTED_HEADERS.items():
            with (BASE / filename).open(encoding="utf-8-sig", newline="") as handle:
                self.assertEqual(next(csv.reader(handle)), header.split(","), filename)
        index = {row["ruta"]: row for row in read_rows("indice_info_user.csv")}
        for filename in EXPECTED_HEADERS:
            self.assertIn("info_user/" + filename, index)
        impact = index["info_user/18_impacto_externo.md"]
        for filename in EXPECTED_HEADERS:
            if filename != "citas_por_paper.csv":
                self.assertIn("info_user/" + filename, impact["source_of_truth"])
        self.assertIn("instancia privada configurada", (BASE / "18_impacto_externo.md").read_text(encoding="utf-8"))

    def test_synthetic_data_detects_invalid_alignment_and_evidence(self) -> None:
        def passes(method: str, fixture: dict[str, list[dict[str, str]]]) -> bool:
            with patch(__name__ + ".read_rows", side_effect=lambda filename: fixture.get(filename, [])):
                result = unittest.TestResult()
                ExternalImpactTests(method).run(result)
                return result.wasSuccessful()

        citation = {"paper_que_cita": "Synthetic external work",
                    "papers_mios_citados": "Synthetic A; Synthetic B",
                    "influencia": "contextual; metodologica"}
        by_paper = [{"numero_citas": "1"}, {"numero_citas": "1"}]
        fixture = {"citas_papers.csv": [citation], "citas_por_paper.csv": by_paper}
        self.assertTrue(passes("test_influence_matches_each_cited_work", fixture))
        self.assertFalse(passes("test_influence_matches_each_cited_work",
                               {**fixture, "citas_papers.csv": [{**citation, "influencia": "contextual"}]}))
        self.assertFalse(passes("test_influence_matches_each_cited_work",
                               {**fixture, "citas_por_paper.csv": [{"numero_citas": "1"}]}))

        reuse = {"obra_externa": "Synthetic review", "trabajo_propio": "Synthetic software",
                 "url_fuente": "https://example.invalid/evidence", "fecha_verificacion": "2000-01-01",
                 "influencia": "sustantiva", "estado_verificacion": "confirmado"}
        method = "test_impact_records_have_evidence_and_controlled_status"
        self.assertTrue(passes(method, {"reutilizaciones_software.csv": [reuse]}))
        self.assertFalse(passes(method, {"reutilizaciones_software.csv": [reuse, reuse]}))
        self.assertFalse(passes(method, {"reutilizaciones_software.csv": [{**reuse, "url_fuente": ""}]}))
        self.assertFalse(passes(method, {"reutilizaciones_software.csv": [{**reuse, "estado_verificacion": "inventado"}]}))

        feedback = {"obra_externa": "Synthetic review", "trabajo_propio": "Synthetic method",
                    "url_fuente": "https://example.invalid/evidence", "fecha_verificacion": "2000-01-01",
                    "valoracion": "critica", "estado": "revisar"}
        method = "test_feedback_has_source_and_status"
        self.assertTrue(passes(method, {"feedback_externo.csv": [feedback]}))
        self.assertFalse(passes(method, {"feedback_externo.csv": [{**feedback, "valoracion": "inventada"}]}))

    def test_influence_matches_each_cited_work(self) -> None:
        rows = read_rows("citas_papers.csv")
        for row in rows:
            with self.subTest(work=row["paper_que_cita"]):
                works = row["papers_mios_citados"].split("; ")
                levels = row["influencia"].split("; ")
                self.assertEqual(len(works), len(levels))
                self.assertTrue(all(works))
                self.assertTrue(set(levels) <= LEVELS)
        by_paper = read_rows("citas_por_paper.csv")
        self.assertEqual(
            sum(len(row["papers_mios_citados"].split("; ")) for row in rows),
            sum(int(row["numero_citas"]) for row in by_paper),
        )

    def test_impact_records_have_evidence_and_controlled_status(self) -> None:
        for filename in ("reutilizaciones_software.csv",
                         "reutilizaciones_cientificas.csv", "menciones_externas.csv"):
            seen = set()
            for row in read_rows(filename):
                with self.subTest(file=filename, work=row["obra_externa"]):
                    self.assertNotIn(None, row)
                    self.assertTrue(row["url_fuente"].startswith("https://"))
                    self.assertTrue(row["fecha_verificacion"])
                    self.assertIn(row["influencia"], LEVELS)
                    self.assertIn(row["estado_verificacion"],
                                  {"confirmado", "parcial", "pendiente", "descartado"})
                    key = (row["obra_externa"], row["trabajo_propio"])
                    self.assertNotIn(key, seen)
                    seen.add(key)

    def test_feedback_has_source_and_status(self) -> None:
        for row in read_rows("feedback_externo.csv"):
            with self.subTest(work=row["trabajo_propio"], source=row["obra_externa"]):
                self.assertNotIn(None, row)
                self.assertTrue(row["url_fuente"].startswith("https://"))
                self.assertTrue(row["fecha_verificacion"])
                self.assertTrue(row["estado"])
                self.assertIn(row["valoracion"], {"positiva", "neutral", "critica", "mixta"})


if __name__ == "__main__":
    unittest.main()
