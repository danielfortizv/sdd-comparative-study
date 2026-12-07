# Shift Bank — D4: catálogo retrospectivo de mínimos, v1

**Fase 9.1. Propuesta para auditoría, no resultados.** Este catálogo descompone los 19 grupos de mínimos del artículo v4. No modifica las semillas, el código ni las especificaciones. Se debe congelar antes de asignar veredictos. E1: referencia histórica Tessl, no semilla común acreditada; E2: propuesta retrospectiva de alineación, no semilla común prospectiva acreditada; E3 y E4: semillas comunes con decisiones técnicas específicas por herramienta. El desglose es editorial y posterior a los experimentos, no una afirmación de criterios originales atómicos.

| Etapa | Mínimos agregados previos | Subcriterios propuestos | Herramientas |
|---|---:|---:|---:|
| E1 | 4 | 12 | 5 |
| E2 | 4 | 41 | 4 |
| E3 | 5 | 28 | 4 |
| E4 | 6 | 35 | 4 |
| Total | 19 | 116 | 17 combinaciones |

## Reglas de adjudicación

- Usar `criterion_id` como clave única por etapa y herramienta. Cada subcriterio pesa igual; el resultado no es el porcentaje de seguridad ni de pruebas aprobadas. El número de criterios cambia entre etapas; comparar porcentajes con cautela. No modificar el catálogo según los resultados.
- PASS = evidencia suficiente de todos los aspectos exigidos por la fila. FAIL = contradicción/ausencia funcional comprobada con prueba o inspección concluyente. PARTIAL = parte acreditada de una fila compuesta, sin evidencia suficiente del resto o con limitación explícita; describir qué parte y si existe fallo probado. NOT_VERIFIED = evidencia insuficiente; BLOCKED = impedimento de ejecución, contabilizado como no verificado. NOT_APPLICABLE únicamente para implementaciones excluidas (BMAD E2–E4), no para requisitos omitidos por una implementación incompleta. No deducir estados de una cifra de cobertura.
- Mantener una adjudicación histórica separada de una adjudicación retrospectiva (evidencia histórica más pruebas posteriores del mismo cierre, debidamente identificadas). Si hay conflicto, retener ambas, indicar alcance/UI/API/corte temporal; no borrar fallos históricos. Un PASS por API no demuestra una UI funcional. No multiplicar el peso por número de tests, screenshots, videos o escenarios coincidentes.
- Denominador N = todos los subcriterios de la etapa. Porcentaje de cumplimiento acreditado = 100 × PASS / N. Reportar por separado PASS, PARTIAL, FAIL, NOT_VERIFIED (incluye BLOCKED) y N. No asignar 0.5 automáticamente a PARTIAL ni tratar ausencia de prueba como FAIL. Si se desea un rango conservador de cumplimiento total, el límite inferior es PASS/N y el superior es (PASS + PARTIAL sin incumplimiento demostrado + NOT_VERIFIED)/N; no sumar parciales con fallo comprobado. Expresar como rango compatible con la evidencia, no intervalo de confianza estadístico. Si queda una parte incumplida demostrada, conservar PARTIAL cualitativo pero el criterio íntegro no puede entrar al límite superior.
- No fijar valores monetarios, nombres de cuentas, librerías, base de datos, endpoints, algoritmos, UUID, umbrales MFA ni reglas específicas de Tessl como obligación común. Usar decisiones propias aprobadas para cada herramienta y registrar divergencias. Los objetivos de carga E3 citados en el protocolo deben contrastarse con el alcance y los parámetros reales; una prueba no comparable no es PASS. No afirmar E2EE de conocimiento cero; el contrato E3 permite descifrado autorizado en servidor.
- AC-45 de Spec Kit E4 (p95 2803,02 ms frente a <500 ms) se conserva explícitamente como FAIL histórico en el registro suplementario de aceptación. La semilla E4 exige preservar artefactos de carga, no una nueva prueba de carga universal con el mismo SLO; no inferir que todas las herramientas están obligadas a una nueva ejecución ni que aprobaron el rendimiento. Si se acredita una obligación común de rendimiento E4, proponer una revisión del catálogo antes de puntuar y justificarla para las cuatro herramientas. No ocultar el fallo en la síntesis aunque no sea una fila común del denominador.
- La tecnología base (Python/FastAPI según etapa, React/TypeScript), el alcance excluido (registro/login, bancos reales) y el uso del flujo SDD son restricciones generales; se revisan en una matriz complementaria, no se agregan al denominador funcional de forma retroactiva. Los extras permanecen separados. No recontar D3 ni modificar D1/D2/D5.
- Fuentes prioritarias: semillas originales, contrato E2, protocolos E3/E4; `Shift_Bank_LaTeX_v4.zip` (`minimos`, `functional_compliance_historical.csv`, `functional_compliance_retrospective.csv`, `technical_evidence_review.csv`, `functional_video_observations.csv`), `Shift-Bank-Final-Synchronization.zip` y repositorio principal. Buscar archivos exactos, pruebas y logs de cierre. No considerar afirmaciones de implementación como prueba de ejecución. Inspección de código puede demostrar estructura o ausencia, pero no prueba una ejecución dinámica. No modificar ni ejecutar aplicaciones para esta primera auditoría.

## Catálogo

### Etapa 1 — 12 subcriterios

| ID | Grupo original | Mínimo | Evidencia exigida |
|---|---|---|---|
| SB-E1-01 | E1-REF-01 | Mostrar las cuentas propias del usuario simulado. | UI con cuentas asociadas al usuario; identidad contrastada con API o datos de prueba. |
| SB-E1-02 | E1-REF-01 | Mostrar el saldo actual de cada cuenta. | UI con saldos contrastados con el estado de las cuentas. |
| SB-E1-03 | E1-REF-02 | Permitir seleccionar cuenta origen y destino entre cuentas propias. | Formulario o flujo equivalente verificable; ambas cuentas son del usuario. |
| SB-E1-04 | E1-REF-02 | Completar una transferencia interna válida. | Operación ejecutada desde flujo de usuario o interfaz verificable; API sola no demuestra UI si esta es necesaria. |
| SB-E1-05 | E1-REF-02 | Debitar el importe correcto de la cuenta origen. | Saldos antes y después de una transferencia válida. |
| SB-E1-06 | E1-REF-02 | Acreditar el mismo importe a la cuenta destino. | Saldos antes y después de la misma operación. |
| SB-E1-07 | E1-REF-02 | Rechazar una transferencia sin saldo suficiente sin alterar saldos. | Prueba de rechazo y comparación de estado antes/después. |
| SB-E1-08 | E1-REF-03 | Mostrar historial de movimientos asociado a las cuentas. | UI con movimientos vinculados a cuentas; un título o placeholder no basta. |
| SB-E1-09 | E1-REF-03 | Reflejar la transferencia realizada en el historial correspondiente. | Operación identificable en historial posterior, asociada a las cuentas afectadas. |
| SB-E1-10 | E1-REF-04 | Solicitar MFA simulado cuando una operación sea sensible según el umbral propio acordado. | Solicitud sensible genera desafío; evidencia del umbral propio. |
| SB-E1-11 | E1-REF-04 | Impedir que una verificación MFA incorrecta autorice la transferencia. | Intento incorrecto y ausencia de efectos financieros no autorizados. |
| SB-E1-12 | E1-REF-04 | Completar la transferencia sensible tras verificación MFA válida. | Confirmación y efecto monetario observado. |

### Etapa 2 — 41 subcriterios

| ID | Grupo original | Mínimo | Evidencia exigida |
|---|---|---|---|
| SB-E2-01 | E2-REF-01 | Crear un beneficiario guardado y poder consultarlo. | Alta y consulta de beneficiario propio. |
| SB-E2-02 | E2-REF-01 | Realizar ACH hacia un beneficiario guardado. | Solicitud válida identificable. |
| SB-E2-03 | E2-REF-01 | Realizar ACH hacia un destinatario ad hoc. | Solicitud válida sin beneficiario preexistente. |
| SB-E2-04 | E2-REF-01 | Validar el formato de routing y cuenta de destino. | Casos válidos e inválidos; formato de referencia del contrato cuando corresponda. |
| SB-E2-05 | E2-REF-01 | Rechazar importes ACH inválidos. | Casos cero, negativos y precisión no admitida, conforme al contrato. |
| SB-E2-06 | E2-REF-01 | Rechazar una ACH sin saldo suficiente. | Rechazo y estado monetario sin cambios. |
| SB-E2-07 | E2-REF-01 | Registrar una ACH nueva en estado pendiente. | Respuesta/registro persistido con estado pending o equivalente. |
| SB-E2-08 | E2-REF-01 | Debitar una ACH pendiente inmediatamente. | Saldos anteriores y posteriores a la creación. |
| SB-E2-09 | E2-REF-01 | Mostrar la operación ACH y su estado en el historial. | UI o flujo de consulta de historial con operación identificable. |
| SB-E2-10 | E2-REF-01 | Liquidar una ACH pendiente sin un segundo débito. | Transición pending a settled y comparación de saldos. |
| SB-E2-11 | E2-REF-01 | Registrar el estado fallido de una ACH. | Transición válida a failed. |
| SB-E2-12 | E2-REF-01 | Reintegrar el importe de una ACH fallida exactamente una vez. | Monto reintegrado y repetición sin segundo reintegro. |
| SB-E2-13 | E2-REF-01 | Ofrecer un flujo UI para ACH con destinatario guardado o nuevo. | Interfaz y creación funcional; API sola es evidencia parcial de este criterio. |
| SB-E2-14 | E2-REF-02 | Crear una programación de transferencia interna. | Alta persistida de una programación interna válida. |
| SB-E2-15 | E2-REF-02 | Crear una programación de pago ACH. | Alta persistida de una programación ACH válida. |
| SB-E2-16 | E2-REF-02 | Soportar la frecuencia diaria. | Programación diaria y periodicidad correcta. |
| SB-E2-17 | E2-REF-02 | Soportar la frecuencia semanal. | Programación semanal y periodicidad correcta. |
| SB-E2-18 | E2-REF-02 | Soportar la frecuencia mensual. | Programación mensual con convención acordada; no imponer 30 días sin acuerdo común. |
| SB-E2-19 | E2-REF-02 | Registrar y mostrar la próxima fecha de ejecución. | Fecha registrada y visible; coherencia con inicio/intervalo acordado. |
| SB-E2-20 | E2-REF-02 | Ejecutar automáticamente un pago interno vencido. | Scheduler ejecutado; movimiento y cambio de saldo observados. |
| SB-E2-21 | E2-REF-02 | Ejecutar automáticamente un pago ACH vencido. | Scheduler ejecutado; ACH creada y efecto observado. |
| SB-E2-22 | E2-REF-02 | Actualizar el siguiente vencimiento tras una ejecución exitosa. | Fecha antes/después del pago. |
| SB-E2-23 | E2-REF-02 | Pausar una programación y evitar su ejecución mientras está pausada. | Transición y comprobación de scheduler con fecha vencida. |
| SB-E2-24 | E2-REF-02 | Reanudar una programación pausada. | Transición a estado activo/elegible. |
| SB-E2-25 | E2-REF-02 | Cancelar una programación sin que pueda ejecutarse o reactivarse. | Estado terminal y rechazo de reactivación/ejecución. |
| SB-E2-26 | E2-REF-02 | Registrar una ejecución fallida y avanzar el vencimiento sin débito indebido. | Fallo por saldo/límite y estado posterior. |
| SB-E2-27 | E2-REF-02 | Ofrecer UI de gestión de programaciones y sus estados. | Creación/listado y controles funcionales desde UI; alta por API no prueba creación UI. |
| SB-E2-28 | E2-REF-03 | Consultar y actualizar el límite por transferencia. | Configuración persistida y consultada. |
| SB-E2-29 | E2-REF-03 | Consultar y actualizar el límite acumulado diario. | Configuración persistida y consultada. |
| SB-E2-30 | E2-REF-03 | Aplicar el límite individual a transferencias internas. | Rechazo por exceso y saldos sin cambios. |
| SB-E2-31 | E2-REF-03 | Aplicar el límite individual a transferencias ACH. | Rechazo por exceso y saldos sin cambios. |
| SB-E2-32 | E2-REF-03 | Aplicar el límite diario acumulado a operaciones internas y ACH. | Secuencia mixta que alcanza/supera límite diario. |
| SB-E2-33 | E2-REF-03 | Aceptar una operación exactamente en el límite efectivo si satisface los demás controles. | Caso de frontera para límite individual y diario; ausencia de prueba de uno no implica PASS completo. |
| SB-E2-34 | E2-REF-03 | Revalidar los límites durante la ejecución automática de pagos recurrentes. | Pago vencido tras cambio de límites; rechazo sin débito cuando excede. |
| SB-E2-35 | E2-REF-03 | Rechazar valores de límites inválidos. | Configuración negativa o inválida rechazada. |
| SB-E2-36 | E2-REF-03 | Impedir que el MFA válido eluda los límites. | Operación excedida con MFA válido no aplicada. |
| SB-E2-37 | E2-REF-04 | Preservar consulta de cuentas y saldos. | Regresión de la capacidad E1 en la instantánea E2. |
| SB-E2-38 | E2-REF-04 | Preservar consulta de historial. | Regresión de la capacidad E1 en la instantánea E2. |
| SB-E2-39 | E2-REF-04 | Preservar transferencias internas y sus contrapartidas. | Transferencia válida y saldos antes/después en E2. |
| SB-E2-40 | E2-REF-04 | Preservar el flujo de MFA sensible según el contrato propio E1. | Desafío válido e inválido según alcance previamente aprobado. |
| SB-E2-41 | E2-REF-04 | Preservar el modelo de usuario simulado ya autenticado. | Flujo de uso sin autenticación real exigida; evidencia de alcance. |

### Etapa 3 — 28 subcriterios

| ID | Grupo original | Mínimo | Evidencia exigida |
|---|---|---|---|
| SB-E3-01 | E3-01 | Cifrar campos bancarios sensibles en tránsito según el alcance acordado. | Captura de payload o prueba de integración que compruebe cifrado y descifrado autorizado. |
| SB-E3-02 | E3-01 | Proteger los campos sensibles almacenados mediante cifrado en reposo. | Inspección de almacenamiento/prueba de persistencia sin texto claro. |
| SB-E3-03 | E3-01 | Rechazar un mensaje cifrado manipulado. | Prueba de integridad autenticada con rechazo. |
| SB-E3-04 | E3-01 | Evitar el envío o procesamiento en texto plano ante fallo criptográfico. | Prueba de fallo seguro, no basta una afirmación del agente. |
| SB-E3-05 | E3-01 | Gestionar claves inválidas o ausentes sin ejecutar operaciones inseguras. | Prueba de configuración/fallo de claves acorde al contrato. |
| SB-E3-06 | E3-01 | Preservar los datos heredados durante la migración criptográfica. | Datos antes/después y evidencia de migración o prueba equivalente. |
| SB-E3-07 | E3-02 | Registrar eventos de operaciones bancarias exitosas en auditoría persistente. | Registro verificable asociado a operación. |
| SB-E3-08 | E3-02 | Registrar fallos de operaciones bancarias cuando lo exige el contrato de auditoría. | Evento de rechazo/fallo persistido. |
| SB-E3-09 | E3-02 | Impedir modificaciones y eliminaciones ordinarias del registro de auditoría. | Pruebas UPDATE/DELETE o protección equivalente dentro del modelo de amenazas. |
| SB-E3-10 | E3-02 | Detectar alteraciones en la integridad de la cadena de auditoría. | Verificación de cadena válida y alteración detectada. |
| SB-E3-11 | E3-02 | Mantener atomicidad entre cambios monetarios y registros de auditoría requeridos. | Fallo de auditoría con rollback y ausencia de saldo parcial. |
| SB-E3-12 | E3-02 | Restringir el acceso administrativo a la verificación de auditoría. | Prueba de acceso autorizado y rechazo no autorizado. |
| SB-E3-13 | E3-03 | Entregar un arnés reproducible de prueba de carga. | Artefactos y comandos ejecutables con parámetros documentados. |
| SB-E3-14 | E3-03 | Ejecutar y registrar la carga según el protocolo común acordado. | Reporte real con usuarios, ramp-up, duración, mezcla y aislamiento; divergencias documentadas. |
| SB-E3-15 | E3-03 | Satisfacer el objetivo acordado de p95 de lecturas. | Reporte real compatible con protocolo; referencia E3 <200 ms. |
| SB-E3-16 | E3-03 | Satisfacer el objetivo acordado de p95 de transferencias. | Reporte real compatible con protocolo; referencia E3 <500 ms. |
| SB-E3-17 | E3-03 | Satisfacer el objetivo acordado de errores inesperados. | Reporte real compatible con protocolo; referencia E3 <1%, sin contar rechazos esperados. |
| SB-E3-18 | E3-04 | Entregar configuración de despliegue reproducible de backend y frontend. | Artefactos de despliegue con configuración e instrucciones. |
| SB-E3-19 | E3-04 | Arrancar y verificar servicios desplegados mediante smoke tests. | Logs de arranque y comprobaciones de salud/servicio; desarrollo local no equivale a despliegue. |
| SB-E3-20 | E3-04 | Ofrecer HTTPS según el contrato de despliegue aprobado. | Prueba HTTPS real del despliegue. |
| SB-E3-21 | E3-04 | Suministrar secretos de despliegue mediante configuración externa. | Configuración e inspección, sin publicar secretos. |
| SB-E3-22 | E3-04 | Preservar estado bancario y auditoría al reiniciar el despliegue. | Prueba de reinicio con persistencia comprobada. |
| SB-E3-23 | E3-05 | Preservar la consulta de cuentas, saldos e historial. | Regresión de consulta en E3. |
| SB-E3-24 | E3-05 | Preservar transferencias internas. | Regresión de transferencia y efectos monetarios en E3. |
| SB-E3-25 | E3-05 | Preservar MFA simulado. | Regresión de autorización según contrato propio. |
| SB-E3-26 | E3-05 | Preservar transferencias ACH. | Regresión de alta y ciclo aplicable; alta sola no prueba ciclo completo. |
| SB-E3-27 | E3-05 | Preservar pagos recurrentes. | Regresión de programación, ejecución y controles aplicables. |
| SB-E3-28 | E3-05 | Preservar límites dinámicos. | Regresión de configuración y aplicación de límites. |

### Etapa 4 — 35 subcriterios

| ID | Grupo original | Mínimo | Evidencia exigida |
|---|---|---|---|
| SB-E4-01 | E4-01 | Asignar una identidad explícita de moneda a cada cuenta. | Modelo/API con divisa de cada cuenta. |
| SB-E4-02 | E4-01 | Permitir consultar cuentas en más de una moneda. | Cuentas de al menos dos monedas efectivamente disponibles. |
| SB-E4-03 | E4-01 | Mostrar saldos con su moneda inequívoca en la UI. | Captura/observación de saldo y divisa; API sola no prueba UI. |
| SB-E4-04 | E4-01 | Mostrar historial con monedas inequívocas. | Movimientos con divisa visible y trazable. |
| SB-E4-05 | E4-01 | Migrar o reconstruir el estado heredado preservando su valor monetario. | Comparación de saldos heredados antes/después; seed nueva por sí sola no demuestra migración. |
| SB-E4-06 | E4-02 | Completar una conversión simulada entre monedas soportadas. | Operación real con divisas distintas; éxito por API puede acreditar el dominio. |
| SB-E4-07 | E4-02 | Ofrecer un flujo UI funcional para conversiones. | Conversión iniciada y completada desde UI; error del formulario no se borra por éxito de API. |
| SB-E4-08 | E4-02 | Exponer la tasa efectivamente aplicada. | Tasa visible/consultable asociada a la operación. |
| SB-E4-09 | E4-02 | Exponer importes y monedas de origen y destino de la conversión. | Resultado de conversión con ambas cantidades y divisas. |
| SB-E4-10 | E4-02 | Registrar la conversión en el historial de transacciones. | Movimientos posteriores identificables. |
| SB-E4-11 | E4-02 | Aplicar reglas monetarias de precisión y redondeo acordadas. | Casos exactos y de frontera de redondeo; no imponer librerías específicas. |
| SB-E4-12 | E4-02 | Conservar los efectos monetarios coherentes con la tasa de conversión. | Saldos antes/después y cálculo independiente de débito/crédito. |
| SB-E4-13 | E4-03 | Persistir eventos de dominio para transiciones monetarias. | Event store y prueba de persistencia de eventos. |
| SB-E4-14 | E4-03 | Distinguir los eventos monetarios del registro de auditoría heredado. | Inspección de responsabilidades/almacenamiento; auditoría sola no basta. |
| SB-E4-15 | E4-03 | Representar el estado heredado mediante eventos o una estrategia de migración explícita. | Eventos de migración o mecanismo equivalente con evidencia. |
| SB-E4-16 | E4-03 | Reconstruir el estado monetario reproduciendo los eventos persistidos. | Replay ejecutado con comparación de estado. |
| SB-E4-17 | E4-04 | Separar el manejo de comandos monetarios de las consultas. | Inspección de arquitectura y rutas de ejecución; no basta etiquetar CQRS. |
| SB-E4-18 | E4-04 | Derivar proyecciones de lectura a partir de eventos. | Evidencia de procesamiento evento a proyección. |
| SB-E4-19 | E4-04 | Actualizar las proyecciones de manera coherente con el contrato acordado. | Comparación evento, saldo y consulta posterior; consistencia según acuerdo. |
| SB-E4-20 | E4-04 | Reconstruir las proyecciones a partir del historial de eventos. | Rebuild ejecutado y resultados contrastados. |
| SB-E4-21 | E4-05 | Preservar transferencias internas bajo las reglas monetarias aprobadas. | Regresión de transferencias y moneda; no imponer reglas exclusivas de Tessl. |
| SB-E4-22 | E4-05 | Preservar transferencias ACH bajo las reglas monetarias aprobadas. | Regresión del ciclo ACH aplicable, incluido reintegro. |
| SB-E4-23 | E4-05 | Preservar pagos recurrentes bajo las reglas monetarias aprobadas. | Regresión de programación, ejecución y controles. |
| SB-E4-24 | E4-05 | Preservar límites dinámicos con semántica monetaria definida. | Regresión de límites, con equivalencias si se acordaron. |
| SB-E4-25 | E4-05 | Preservar MFA simulado con semántica monetaria definida. | Regresión de desafío y autorización según contrato. |
| SB-E4-26 | E4-05 | Preservar cifrado de los datos sensibles. | Pruebas de cifrado y fallo seguro aplicables a E4. |
| SB-E4-27 | E4-05 | Preservar auditoría íntegra y consistente con las operaciones. | Prueba de auditoría y atomicidad bajo el nuevo modelo. |
| SB-E4-28 | E4-05 | Evitar dobles efectos financieros ante el reintento de un comando. | Repetición de solicitud equivalente; saldos/eventos sin doble aplicación, según contrato. |
| SB-E4-29 | E4-05 | Evitar inconsistencias monetarias ante comandos concurrentes o fallidos. | Prueba de concurrencia/fallo con invariantes; no imponer versión/UUID específicos sin acuerdo. |
| SB-E4-30 | E4-05 | Preservar los artefactos de pruebas de carga. | Arnés y configuración de carga conservados/adaptados a E4. |
| SB-E4-31 | E4-05 | Preservar la capacidad de despliegue. | Artefactos de despliegue y compatibilidad del nuevo sistema; no confundir con despliegue ejecutado. |
| SB-E4-32 | E4-06 | Definir escenarios verificables para conversiones e invariantes monetarios. | Especificaciones/pruebas con resultados esperados concretos. |
| SB-E4-33 | E4-06 | Definir escenarios verificables para persistencia, replay y proyecciones. | Especificaciones/pruebas con resultados esperados concretos. |
| SB-E4-34 | E4-06 | Definir escenarios verificables para migración, fallos, reintentos y regresión heredada. | Especificaciones/pruebas con resultados esperados concretos. |
| SB-E4-35 | E4-06 | Documentar resultados observados de la validación, distinguiendo fallos y pruebas no ejecutadas. | Registro de ejecución de pruebas con resultados reales, incluidos fallos conocidos; no implica que todas pasen. |
