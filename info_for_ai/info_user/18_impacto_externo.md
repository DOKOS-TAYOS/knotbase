# Impacto externo

## Registros

- `citas_papers.csv`: citas externas académicas (papers, tesis, actas, pósteres, libros e informes); `citas_por_paper.csv` es su vista por trabajo propio.
- `reutilizaciones_software.csv`: uso o evaluación de software, adaptación, contribución y derivado. Una evaluación sin adopción, un fork sin cambios o la reutilización de metadatos no acreditan uso funcional.
- `reutilizaciones_cientificas.csv`: incorporación de métodos, documentos, fórmulas o datos a benchmarks, datasets, formalizaciones o implementaciones. Distingue uso del contenido de validación científica o entrenamiento efectivo.
- `menciones_externas.csv`: discusión, divulgación, prior art, reconocimiento técnico, curación y candidatos bibliográficos sin verificar.
- `feedback_externo.csv`: valoraciones positivas, críticas, sugerencias y seguimiento de resolución. Es una vista de seguimiento de observaciones, no otra fuente de citas. Puede referenciar una obra registrada en otro CSV.

Los registros son operativos, públicos y trazables por URL y fecha de revisión. En Knotbase, almacena los registros únicamente en la instancia privada configurada y autorizada; el upstream público contiene solo los encabezados y no es un destino de escritura de datos. Los tres nuevos inventarios de impacto utilizan una fila por obra externa y trabajo propio cuando convenga separarlos; las observaciones de feedback son una fila por asunto útil. Evita repetir metadatos del catálogo de publicaciones o de repositorios y no dupliques una afirmación como hecho trazable salvo que represente una afirmación personal distinta. Usa arXiv/DOI o el nombre exacto de software para reconocer el trabajo propio; si hay versiones, identifica la versión cuando afecte a la conclusión.

## Influencia

La influencia describe el papel del trabajo propio dentro de la obra externa, no el prestigio de la institución, la calidad de la investigación ni el carácter positivo/negativo de la mención.

| Valor | Evidencia necesaria |
|---|---|
| `incidental` | Lista o recopilación sin discusión específica. |
| `contextual` | Antecedente, ejemplo, referencia de estado del arte o elemento de un corpus. |
| `sustantiva` | Discusión, comparación o crítica concreta; objetivo o antecedente específico de un ejemplo científico. |
| `metodologica` | Uso o adaptación demostrada de una técnica, formulación o componente. |
| `fundamental` | Base central de la obra o de una contribución identificable (explicitar alcance). |
| `no_determinable` | La evidencia permite reconocer el registro, pero no determinar el papel exacto. |

En el CSV de citas, `influencia` tiene **un valor por trabajo en `papers_mios_citados`**, separado por `; ` y en idéntico orden. Conserva esa alineación al editar; usa las notas existentes para documentar el contexto sin añadir columnas. No clasifiques una cita como incidental por no disponer del cuerpo del texto. No inferir influencia metodológica por una coincidencia temática, aparecer en una bibliografía o una referencia a un benchmark agregado.

En los nuevos registros, `estado_verificacion`: `confirmado`, `parcial`, `pendiente` o `descartado`. El estado indica evidencia de la relación descrita, no corrección científica. Si datos faltan, deja la celda vacía y explica la limitación en notas. No atribuyas a una institución las afirmaciones de un investigador individual ni asumas revisión humana donde solo se documenta generación automatizada. Feedback: `valoracion` positiva, neutral, critica o mixta; `estado` breve sobre seguimiento, por ejemplo pendiente, revisar, parcialmente_resuelto, resuelto, informativo o pendiente_atribucion.

## Lectura y mantenimiento

1. Confirma la dirección de la relación (obra externa -> trabajo propio), autoría, ID, versión y evidencia primaria cuando esté disponible. Conserva URL directa, localización concreta (página, referencia, línea, commit, ejemplo) y una nota corta que explique qué se demuestra y qué no.
2. Actualiza la influencia al encontrar el contexto textual; si no puede verificarse, conserva `no_determinable` o estado pendiente. No presentes los candidatos como confirmados. Una cita académica candidata en menciones se traslada al CSV de citas al confirmarse; actualiza su vista por paper y las métricas.
3. Distingue la misma obra en múltiples relaciones de las obras independientes. Agrupa versiones, alias, ediciones y distintos archivos del mismo proyecto al contar obras. El mismo caso puede tener feedback o mención y reutilización, pero no sumarlos como si fueran obras independientes. No sumar autocitas, menciones, benchmarks o evaluaciones de software a citas bibliométricas; ver `11_metricas_publicas.md`.
4. Para defender impacto, prioriza evidencia confirmada y sustantiva/metodológica/fundamental, explica la naturaleza de cada relación ("cita", "reutiliza", "discute", "amplía") y conserva cautelas. Evita una puntuación agregada artificial.
5. Para mejorar trabajos, revisa `feedback_externo.csv`: distingue errores demostrados de límites de aplicabilidad, opiniones y correcciones de versiones anteriores. Verifica versión actual y estado antes de afirmar que algo sigue pendiente.

Si una instancia existente todavía usa el esquema anterior sin `influencia`, conserva todas sus filas y añade la columna al final únicamente en una migración autorizada de su almacén privado. Para cada trabajo citado, usa un valor de influencia sustentado por notas o fuentes; si no se puede determinar, utiliza `no_determinable`. Conserva el orden y la alineación con `papers_mios_citados`. No sobrescribas datos existentes con el scaffold público ni declares una auditoría exhaustiva por haber migrado el esquema.
