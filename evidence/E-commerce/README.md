# Métricas de E-commerce / E-commerce metrics

**Revisión vigente: V10.** Los ocho Excel de las carpetas `Etapa 1` a `Etapa 4` parten de **Ecommerce_cobertura_estimada_v9** e incorporan la recuperación documentada V10. El artículo V9 no se ha sobrescrito; debe actualizarse siguiendo [la guía para el chat de LaTeX](actualizacion_v10/ACTUALIZAR_ARTICULO.md). Cada etapa tiene una versión en español y otra en inglés. Se conserva la estructura de referencia de Calculadora/Tetris y se añaden el resumen funcional, retroalimentación de implementación, alcance/fuentes y distribución documental que permiten contrastar el artículo.

The eight Spanish/English workbooks now include V10 recovered metrics. Article V9 is retained as the historical baseline and awaits the documented V10 update. Numeric cells agree across both languages. Existing source measurements remain unchanged except where a later article revision explicitly supersedes them.

## Recuperación V10 / V10 recovery

`actualizacion_v10/metricas_canonicas_v10.json` es la fuente vigente compartida para Excel y LaTeX. El paquete incluye el registro de obligaciones con cita/línea/decisión, diferencias LOC por archivo, documentos históricos recuperados y un generador de tablas/macros/gráficas para el artículo. Se completaron **91 N/D por idioma**, se reclasificaron **13 créditos como N/A** y quedan **15 N/D de telemetría de Kiro**. Se verificaron 2104 condiciones, igualdad numérica entre idiomas y ausencia de errores de Excel.

El recuento F/NF se revisó para E1–E4 con una metodología explícita; los totales antiguos E1 permanecen en `legacy_atomic_requirements`, pero no se usan para las nuevas series. El cumplimiento funcional, las incidencias y la cobertura conservan V9. La cobertura E2 sigue siendo estimada. `verificacion_v10.json` registra resultados y límites de validación.

## Conciliación histórica V9 / Historical V9 reconciliation

Estos informes describen la conciliación **anterior a V10**, no certifican igualdad del artículo V9 con los Excel actuales. `conciliacion_articulo_v9.csv` detalla 1530 comparaciones entre celdas de los ocho libros y las 31 tablas de métricas del artículo, respetando la precisión publicada. `conciliacion_articulo_v9.json` resume las comprobaciones. También se contrastaron las 366 filas de las matrices funcionales y las 31 incidencias de implementación. Las fórmulas de costos, densidad, cumplimiento, extras y cobertura estimada fueron comprobadas; no se ejecutaron nuevas pruebas de las aplicaciones ni se modificó el artículo.

The CSV records cell-by-cell reconciliation against the article tables at their published precision. Code-review matrices and implementation incident IDs are also checked. Workbook calculations were checked independently of application test execution.

## Fuentes conservadas V9 / Retained V9 sources

- `fuentes/articulo-v9/etapas_ecommerce/`: copia de los archivos LaTeX de V9, incluidos mínimos, cumplimiento, extras, revisión humana y trazabilidad de cobertura.
- `fuentes/articulo-v9/auditoria_funcional/`: matrices V2, resumen y justificaciones que alimentan V9.
- `fuentes/articulo-v9/incidencias_implementacion_v5.json`: incidencias, relevancia, estado y evidencia de implementación de V5 conservadas en V9.
- `fuentes/articulo-v9/auditoria_cobertura/`: cobertura de líneas medida E1 y estimaciones orientativas E2, con reportes y trazabilidad.
- `fuentes/articulo-v9/manifest_v9.json`: hashes de las fuentes de esta revisión.

Los archivos directamente bajo `fuentes/` preservan la auditoría histórica del 9 de noviembre. Su `manifest.json` sigue verificando aquellas copias. Sus notas antiguas de pendientes y cobertura no sustituyen las revisiones posteriores en `articulo-v9/`. Los paths históricos dentro de las evidencias se conservan como referencias a su ubicación de origen.

Historical November 9 inputs are retained under `fuentes/` for provenance. Later V9 functional/coverage/feedback sources supersede their earlier unavailable-data statements. Two manifests separately identify the historical sources and the article revision.

## Definiciones / Definitions

- Densidad documental = **LOD / archivos**, en líneas por archivo, como el artículo. La versión inicial de los Excel conservaba la recíproca de la plantilla y fue corregida.
- Cobertura E1: **line_coverage medida**: OpenSpec 88,70%; Spec Kit 96,90%; Tessl 97,40%; BMAD 89,10%; Kiro 89,50%. Incluye suites complementarias de evaluación.
- Cobertura E2: **estimada, no medida**: promedio aritmético E1/E3. OpenSpec 50,75%; Spec Kit 86,60%; Tessl 54,90%; Kiro 85,50%. La celda usa una fórmula y los extremos medidos aparecen en la hoja de alcance. Se excluye del cumplimiento y de las variaciones entre etapas.
- Cumplimiento: revisión de código del artículo sobre **30 mínimos E1, 10 E2, 18 E3 y 26 E4**. El catálogo histórico de 36 casos es un instrumento diferente. C/NC no afirma una nueva ejecución E2E ni equivale al número de requisitos atómicos de especificación.
- Retroalimentación humana: problemas de aplicación, pruebas, compilación, arranque y despliegue entregados. Se distingue corregido de vigente; los fallos heredados pueden repetirse entre etapas.
- N/D = no disponible; N/A = no aplica; NE = no ejecutado; ≥ = subtotal observado. BMAD solo se ejecutó en E1; las hojas funcionales conservan N/A para BMAD E2–E4, como el artículo, y las cuantitativas usan NE.
- Los costos son el escenario fijo del estudio, no facturación: USD 1,50/millón entrada nueva, 0,15/millón caché, 9,00/millón salida y 0,03/crédito Kiro. Entrada total incluye caché.
- Las especificaciones son volumen acumulado retenido desde E2. El baseline documental OpenSpec E1 es 200 líneas; el inventario posterior de 205 no se mezcla con ese snapshot. V10 recuperó sus cuatro documentos de las primeras respuestas de lectura de la sesión inicial: 15, 40, 28 y 117 líneas; sus cinco números ya están disponibles.
- Los 15 N/D restantes por idioma son: tokens de entrada/caché/salida de Kiro E1–E4 (12), llamadas a herramientas Kiro E1 (1) y procesamiento CLI Kiro E3–E4 (2). Los créditos de herramientas distintas de Kiro son N/A.

V10 supersedes V9 for documentary requirement counts, recovered LOC deltas, OpenSpec E1 distribution and non-Kiro credit availability. Other V9 dimensions are preserved. E2 coverage is explicitly an estimate, not a test measurement or compliance result. Application/runtime limitations in the source evidence remain in force.
