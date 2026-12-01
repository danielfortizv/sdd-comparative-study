# Documentación de métricas e-commerce — copia de trabajo

Se completó la estructura de las cinco dimensiones para E1–E4 con los datos recuperables. BMAD aparece únicamente en E1; E2–E4 se marcan NE. Los pendientes se explican en PENDIENTES_METRICAS.md y en el apéndice del documento.

## Qué abrir o subir a Overleaf

- `proyecto_latex`: copia completa del proyecto original, con integración e-commerce.
- `proyecto_latex/revision_ecommerce.tex`: documento independiente de revisión, compilado correctamente con el compilador de la aplicación. Selecciónalo como documento principal para leer solo e-commerce.
- `proyecto_latex/main_articulo_practico.tex`: entrada en la raíz para el artículo completo. Sus rutas relativas resuelven correctamente. El artículo completo se detiene en un error heredado de Tetris E3 (tetris-etapa3-overleaf.tex:223). La entrada incluye un pequeño alias de compatibilidad para una opción inválida de boxplots en calculadora; no se cambiaron los archivos de esos casos.

El compilador integrado confirma la revisión e-commerce, pero no devuelve un PDF exportable. No se afirma que se haya realizado una inspección visual de páginas renderizadas.

## Archivos modificados

Solo se modificaron dos archivos originales de la copia: `articulo_practico/comparativa_practica.tex` para integrar las cuatro etapas y la síntesis, y `articulo_practico/articulo_main.tex` para agregar el apéndice. Las demás fuentes originales, incluidos los otros casos de estudio y el estándar, conservan sus hashes.

Se agregaron `etapas_ecommerce/etapa1.tex` a `etapa4.tex`, `sintesis.tex`, `apendice.tex` y las dos entradas de compilación de la raíz.

## Datos y reproducibilidad

`datos_auditados/metricas-ecommerce.csv` contiene el resumen; `ecommerce-final.json`, el contexto, subtotales, reconciliaciones y fuentes; `sonarqube`, doce exportaciones con CE SUCCESS, métricas, issues, quality gate y manifiestos; `especificaciones-inventario.csv`, el conteo documental; `requisitos-unidades-nativas.csv`, un ledger de unidades sin confundirlas con requisitos atómicos.

Los scripts se ejecutan desde esta carpeta de entrega dentro del workspace original:

1. `python collect_ecommerce.py` reconstruye consumo y volumen documental desde las evidencias preservadas.
2. `python scan_sonar.py` analiza copias locales de producción y exporta resultados. Requiere la instancia temporal instalada por `setup_sonar_local.py`; no usa modelos ni GCP. Omite proyectos ya exportados. Los binarios y credenciales locales no se incluyen en la entrega.
3. `python write_article.py` regenera las secciones e-commerce desde los datos auditados. Solo integra una vez las secciones del artículo.
4. `python package_delivery.py` comprueba integridad y reconstruye los ZIP.

La primera medición de Kiro E4 incluyó una copia de build; se sustituyó por el análisis que la excluye. La exportación sustituida queda separada en `sonarqube/superseded-build-exclusion` y no alimenta tablas ni CSV finales.

No se modificó el ZIP original ni el código de las aplicaciones. No se volvieron a ejecutar tests que pudieran alterar sus bases. La comprobación `verificacion-entrega.json` documenta los archivos originales intactos y los hashes de las fuentes analizadas. Los datos Sonar son posteriores a la generación y no se presentan como mediciones históricas del día de implementación.
