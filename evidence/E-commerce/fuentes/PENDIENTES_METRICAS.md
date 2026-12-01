# Datos pendientes y cómo resolverlos

No se sustituyeron datos ausentes por ceros ni se inventaron mediciones.

| Dato | Alcance pendiente | Cómo resolverlo |
|---|---|---|
| Facturación real | Todas las herramientas/etapas | Exportación de Cloud Billing atribuible a fechas, proyecto y sesiones; un total agregado en COP no identifica este experimento. Los USD del documento son un escenario editorial. |
| Consumo cerrado | OpenSpec E1 (specs previas), E3/E4 y Spec Kit E3 (intentos interrumpidos); Kiro E3 (intento IDE) | Recuperar estadísticas finales originales o historial nativo. Se conservan subtotales observados, no estimaciones del faltante. |
| Tokens Kiro | Todas las etapas | El proveedor no los expone en la evidencia disponible. No convertir créditos a tokens. |
| Tiempo comparable | Kiro CLI E3/E4 y variaciones temporales entre instrumentos | Requerir telemetría de procesamiento. El reloj incluye esperas y no reemplaza tiempo activo. |
| # Req y Req/CLOD | E2–E4 | Revisar y descomponer cláusulas del ledger requisitos-unidades-nativas.csv, deduplicando enmiendas con el criterio atómico de E1. Contar IDs automáticamente no es equivalente. |
| LOC Nu. / LOC Del. | E2–E4 | Definir un protocolo comparable de diferencias de código y aplicarlo a snapshots válidos. La diferencia neta o los cambios del CLI no sirven para recuperar ambas cantidades. |
| Cinco números OpenSpec E1 | Snapshot documental de 200 líneas | Recuperar los cuatro artefactos en esa revisión; el árbol conservado suma 205 líneas tras correcciones posteriores. |
| Cumplimiento común completo | E1 OpenSpec/Spec Kit/Tessl y E2–E4 de las cuatro herramientas | Ejecutar matriz independiente por mínimo, sobre copias aisladas. Tests nativos aprobados no equivalen a 100 % de requisitos. |
| Extras y UX homogénea | Todas las etapas | Revisión documentada de Apoyo/Redund. y observaciones visuales bajo el mismo instrumento. Las decisiones delegadas de E2 no son extras por defecto. |
| Revisión humana comparable | Tiempo activo, severidad instrumentada, defectos únicos de specs | Registros de revisión con límites uniformes. La clasificación cualitativa retrospectiva incluida no sustituye esas mediciones. |
| Docker y CI remoto | E3/E4 | Ejecutarlos en un entorno compatible. Aquí solo hay evidencia de ejecución nativa local y archivos entregados. |

La calidad SonarQube de E2–E4 sí se recuperó: doce análisis locales el 9 de noviembre, con versiones de servidor y analizadores iguales a E1. No consumieron créditos GCP.

La cobertura formal utiliza los XML/LCOV conservados, remapeados al alcance de producción. No se volvió a ejecutar ninguna suite ni se modificaron bases normales. Los reportes originales no vinculan su revisión final mediante un hash; se declara esa limitación retrospectiva.

El proyecto completo presenta además un error heredado de compilación en Tetris E3, línea 223. El contenido de ese archivo permanece idéntico al ZIP original. La revisión independiente de las cuatro etapas de e-commerce sí compiló.
