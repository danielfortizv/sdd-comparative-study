# Actualización del artículo de E-commerce desde los Excel V10

Este paquete está preparado para el chat **Definir flujo para editar LaTeX**. La base del artículo es `output/Ecommerce_cobertura_estimada_v9`; los ocho Excel de `evidence/E-commerce/Etapa 1` a `Etapa 4` ya tienen los valores V10.

## Flujo recomendado

Usar **una fuente canónica compartida**, sin transcribir cifras desde capturas ni volver a contar requisitos en el chat del artículo. `metricas_canonicas_v10.json` contiene los valores que alimentan los Excel. `generar_latex.py` produce las entradas de tablas y gráficas con la misma fuente, usando solo la biblioteca estándar de Python.

Desde cualquier directorio:

```powershell
python "C:\Users\jeron\OneDrive\Escritorio\uni\implementacion Ecommerce\sdd-comparative-study\evidence\E-commerce\actualizacion_v10\generar_latex.py"
```

Trabajar en una **nueva copia V10** de la entrega V9. Conservar V9 y las aplicaciones originales. Copiar `latex_generado` a `etapas_ecommerce/datos_v10` en la nueva entrega. Cargar una sola vez, antes de las tablas:

```latex
\input{etapas_ecommerce/datos_v10/metricas-v10}
```

Las macros separan valor numérico de presentación:

```latex
% Texto/tablas: formato español, precisión de publicación.
\ECDisplay{2}{openspec}{req-total}
\ECDisplay{2}{openspec}{req-clod}
% Coordenadas PGFPlots: número sin separadores de millares y punto decimal.
\ECValue{2}{openspec}{req-total}
```

Herramientas: `openspec`, `speckit`, `tessl`, `bmad`, `kiro`. No duplicar los valores literales en tablas y gráficas.

## Sustituciones necesarias

1. **Dimensión C, E1–E4:** sustituir los totales de requisitos y Req/CLOD por V10. Los totales de E1 también se revisaron, porque el registro histórico combinaba criterios heterogéneos. Conservar ese historial como procedencia, no como la serie usada en tablas o regresiones nuevas. Las tablas `especificaciones-eN.tex` mantienen las siete columnas del artículo V9. `desglose-requisitos-eN.tex` permite añadir el desglose F/NF en el lugar apropiado sin sobrecargar la tabla principal.
2. **Gráficas y síntesis de C:** actualizar puntos, rangos, etiquetas, narrativas, variaciones y rectas Req–LOD. `datos-graficas-eN.json` y `tendencias_v10.json` contienen puntos y ajustes OLS reproducibles. E2–E4 ya tienen requisitos disponibles: retirar las notas que decían que no era posible calcularlos. No mezclar los requisitos documentales con los 30/10/18/26 mínimos de cumplimiento funcional.
3. **LOC E2–E4:** rellenar altas/bajas con `loc-eN.tex`. Mantener explícito que son diferencias **léxicas de líneas de producción** frente al snapshot inicial heredado, no las métricas new_code de Sonar ni la resta de sus NCLOC. E2 parte del árbol realmente heredado con correcciones documentadas de E1; no afirmar que parte de la primera implementación congelada.
4. **OpenSpec E1:** los cuatro volúmenes históricos recuperados son 15, 40, 28 y 117 líneas y suman 200. Completar sus cinco números, puntos y boxplot usando `distribucion-e1.tex` y `datos-graficas-e1.json`. Q1=24,75; mediana=34; Q3=59,25; mínimo=15; máximo=117. El árbol posterior de 205 líneas sigue siendo otra revisión.
5. **Créditos en A:** las 13 celdas de créditos de herramientas distintas de Kiro pasan de N/D a **N/A**. `sustituciones_celdas.csv` y las macros `credits` contemplan esa distinción. No alterar los costos estimados ni convertir créditos en tokens.
6. **Metodología y pendientes:** integrar `metodologia-v10.tex`, ajustando referencias/estilo. Retirar las notas antiguas que declaraban pendientes el recuento, LOC y cuartiles recuperados. Mantener N/D para los tokens de Kiro E1–E4, tool calls de Kiro E1 y tiempo de procesamiento CLI Kiro E3–E4.
7. **Conservar V9:** cumplimiento funcional, extras, retroalimentación de implementación, consumo/costos y cobertura permanecen iguales salvo la clasificación de créditos indicada. En particular, E2 conserva la **cobertura estimada, no medida**, excluida de cumplimiento y variaciones de cobertura. No se ejecutaron nuevas suites de aplicaciones en esta recuperación.

## Evidencia y reglas del recuento

- `requisitos_atomicos_ledger.csv/json`: obligación, cita original, archivo, línea, categoría F/NF, decisión, duplicado/sustituido y clave de normalización.
- `decisiones_revision.json`: correcciones explícitas de descomposición/clasificación tras inspeccionar las cláusulas originales.
- `specs_fuente/`: documentos usados para el recuento, incluidos los 117 renglones no vacíos de la especificación histórica OpenSpec E1 recuperada.
- `loc_por_archivo.csv` y `loc_recuperadas.json`: hashes de código inicial/final, conteos por archivo, sumas y base de comparación.
- `openspec_e1_respuestas_lectura.json` y `openspec_e1_volumen_recuperado.json`: payloads históricos, identificadores de llamada y hash de la sesión original.
- `metricas_recuperadas_v10.csv`: resumen nuevo/antiguo para revisar el cambio metodológico.
- `verificacion_v10.json`: resultados de validación de los ocho Excel y el paquete.

La unidad de recuento es una obligación normativa verificable de menor nivel. Se separan acciones independientes; un padre con hijos explícitos se sustituye por ellos; escenarios/ejemplos/tareas no se cuentan otra vez; se excluyen duplicados y enmiendas reemplazadas. Un conjunto de campos de una respuesta se trata como un criterio de completitud salvo descomposición explícita en hijos. Se incluyen exclusiones formuladas como restricciones normativas. La clasificación F/NF es analítica y documentada, no un dato de telemetría ni una puntuación de calidad. Los modelos nativos conservan diferencias de granularidad, por lo que estas cantidades describen documentación, no calidad o cumplimiento.

## Validación de la nueva entrega LaTeX

- Comprobar cada tabla afectada contra `metricas_canonicas_v10.json`, usando `requirements`, `functional_requirements`, `nonfunctional_requirements`, `req_clod`, `added_loc` y `deleted_loc`; **no usar `legacy_atomic_requirements`** para tablas o gráficas actuales.
- F + NF debe coincidir con el total; Req/CLOD = total/LOD × 100. No usar los mínimos de dimensión D como numerador.
- Regenerar el paquete mediante `generar_latex.py`; los comentarios de `metricas-v10.tex` registran el SHA-256 del JSON. No editar manualmente cifras en esos archivos generados.
- Recalcular las variaciones de los indicadores que cambian, a partir de la nueva serie completa. Conservar las restricciones de comparabilidad de V9 para OpenSpec E1/E2 y el alcance temporal de LOC.
- Compilar la nueva entrega, revisar visualmente las páginas modificadas y verificar referencias/etiquetas, tablas, boxplots y ejes de las gráficas. Si los valores V10 se integran mediante macros, comprobar su expansión real en tablas y coordenadas.
- Guardar una carpeta y un ZIP **V10**, con registro de diferencias respecto de V9. No sobrescribir V9 ni cambiar otros casos de estudio.

## Mensaje listo para el otro chat

> Continúa la actualización del artículo desde la entrega Ecommerce_cobertura_estimada_v9. Lee el archivo `C:\Users\jeron\OneDrive\Escritorio\uni\implementacion Ecommerce\sdd-comparative-study\evidence\E-commerce\actualizacion_v10\ACTUALIZAR_ARTICULO.md` y usa el JSON canónico y el generador indicados. Los ocho Excel ya contienen V10. Crea una entrega LaTeX V10 consistente con esos datos, actualizando tablas, gráficas, tendencias, variaciones y notas metodológicas; conserva V9 y los demás casos. Los totales de requisitos E1 se revisaron y no deben mezclarse con los históricos. La cobertura E2 sigue siendo estimada. Compila y revisa visualmente las páginas afectadas antes de entregar el ZIP.
