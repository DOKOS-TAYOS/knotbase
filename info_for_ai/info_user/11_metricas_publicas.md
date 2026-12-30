# metricas publicas

No verified user records have been installed. This is an intentionally empty derived view. Populate only from authorized sources in the user's configured private knowledge store; preserve provenance, visibility, review status, and the canonical-to-derived dependency declared in `indice_info_user.csv`.

## Regla de uso

Distingue entre métricas externas de plataforma y métricas derivadas de los datos trazables del mapa.

Las métricas externas son instantáneas y **no deben guardarse como atributos permanentes**. Cuando se reutilicen, conserva siempre la fecha de observación y distingue contadores exactos de cifras redondeadas.

Las métricas derivadas pueden recalcularse desde los CSV canónicos o derivados indicados en cada sección. Su valor es reproducible para el estado concreto de esos datos, pero tampoco debe presentarse como una propiedad atemporal: cambia cuando se actualiza el corpus.

## Impacto bibliográfico derivado del mapa

Fuente de cálculo: `citas_por_paper.csv`, derivado de `citas_papers.csv` y del catálogo bibliográfico. El catálogo de citas externas excluye autocitas y conserva la procedencia y fecha de verificación de cada obra citante.

Para métricas **por trabajo científico**, se agrupan las versiones conocidas tanto del trabajo citado como de la obra citante: cuenta una sola vez cada relación entre familias bibliográficas y excluye autocitas y candidatos no verificados. Los CSV conservan las referencias de detalle por versión. No presentes cifras sin datos verificados.

El h-index es el mayor valor `h` para el que existen al menos `h` familias con `h` o más citas. El g-index es el mayor valor `g` para el que las `g` familias más citadas acumulan al menos `g²` citas. Estas son métricas internas conservadoras del corpus verificado, no una copia de los índices de plataformas externas; su cobertura puede diferir.

## Impacto externo complementario

Consulta `18_impacto_externo.md` para la escala de influencia y los registros de reutilización de software, reutilización científica, menciones y feedback. Recalcula sus cifras por categoría a partir de los CSV de origen. No los agregues a las citas, al h-index o al g-index ni contabilices como adopción una evaluación rechazada, un simple uso de metadatos o un candidato pendiente.
