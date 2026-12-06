# Expediente técnico ASC-01
La tabla permite localizar cada entrega técnica de la tabla 7.1 de la guía UIE. Los PDF individuales conservan la numeración de la [memoria integrada](Memoria_tecnica_ASC01.pdf) y tienen marcadores propios. El ámbito de aceptación es el laboratorio con un ascensor simulado y una campaña física de puerta.

|Criterio y peso|Entregable y extensión|Evidencia evaluable|Límite o condición de aceptación|
|---|---|---|---|
|A1 · 7 %|[CONOPS, 7 páginas](entregables/01_CONOPS.pdf)|OV-1, seis capacidades priorizadas, actores, escenarios de uso, objetivos trimestrales, glosario y retorno humano.|Pendiente contrastar el concepto con una persona ajena al desarrollo. [Procedimiento](../docs/implantacion.md).|
|A2 · 7 %|[Especificación de 24 requisitos](entregables/02_Requisitos.pdf) y [fichas individuales](../docs/fichas_requisitos.md)|Cada obligación tiene origen, componente, prioridad, método, lugar, caso y estado. [Matriz filtrable en ambos sentidos](trazabilidad.csv).|REQ-0023 y REQ-0024 requieren registros del edificio.|
|A3 · 10 %|[Diseño, 11 páginas](entregables/03_Diseno.pdf)|Estructura del anexo 10.4, decisiones y alternativas, hardware y software, conectores, persistencia previa a la inferencia, flujos y asignación a pruebas.|La arquitectura corresponde a un único host de borde y un activo.|
|A4 · 8 %|[Pasarela, 7 páginas](entregables/04a_Interfaz_pasarela.pdf), [mantenimiento, 5](entregables/04b_Interfaz_mantenimiento.pdf) y [campaña, 5](entregables/04c_Interfaz_campana.pdf)|Una especificación por sistema externo. Cinco [fichas de tag](../docs/fichas_tags.md), V/Q/K por lectura, UTC, ejemplos, desconexión, histórico y acceso con credenciales.|El activo virtual comparte reloj. El desfase de los instrumentos reales se medirá en instalación.|
|A5 · 5 %|[Maqueta, 2 páginas](entregables/05_Maqueta.pdf) y [activo 3D glTF](../maqueta.gltf)|Nodos con serie y revisión, tags asociados y persistencia de la pieza instalada al abrir una orden. [Inventario](../docs/inventario.md).|Calibraciones y series físicas pendientes del levantamiento del activo.|
|A6 · 12 %|[Cinemática, 1 página](entregables/06_MOD-001.pdf), [diagnóstico, 2](entregables/06_MOD-002.pdf) y [puerta, 1](entregables/06_MOD-003.pdf)|Fichas con entradas, salidas, rangos, ajuste, contraste y límites. [Modos de fallo](../docs/fallos.md), [ensayos](../evidencia/ensayos.json) y [validación física de puerta](../evidencia/validacion_puerta.json).|La campaña real valida la vibración a un minuto de una puerta de otro equipo. La probabilidad de avería de tracción procede de perfiles sintéticos.|
|A7 · 5 %|[Procedimientos de despliegue](entregables/07_Despliegue.pdf), [Compose de laboratorio](../compose.yaml) y [perfil piloto](../compose.piloto.yaml)|Arranque, parada, copia y restauración, navegador real, perfiles separados, TLS mutuo y [ejecución en una segunda máquina](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions/runs/47513997367).|El piloto necesita certificados del centro y dos credenciales de rol.|
|A8 · 3 %|[Matriz e informe, 5 páginas](entregables/08_Verificacion.pdf) y [sostenimiento, 2 páginas](entregables/09_Sostenimiento.pdf)|Resultados por requisito, responsable y periodicidad, conservación de evidencia, gestión de incidencias, actualización y revalidación.|Los resultados de explotación permanecen abiertos hasta disponer de muestras y partes comparables.|
|A9 · 3 %|[Memoria integrada](Memoria_tecnica_ASC01.pdf) y [fuentes editables](../docs/)|Índice navegable, glosario operacional, bibliografía, tablas, figuras y programas para repetir los resultados.|Las extensiones del capítulo 7 son orientativas. La paginación global facilita cotejar cada PDF con la memoria.|

## Cinco comprobaciones del apartado 7.2

1. **Flujo automático.** La pasarela emite un lote, el borde confirma su persistencia y el panel consulta la ventana con fecha y calidad. El ensayo de despliegue observa normalidad, alarma, corte y recuperación mediante HTTP.
2. **Validación con mediciones reales.** MOD-003 usa los primeros 326 minutos para ajustar y reserva los últimos 140 para evaluar 139 predicciones. MAE de 1,8631 dB y RMSE de 5,6639 dB. La persistencia consigue un MAE de 1,3171 dB. El informe conserva el resultado desfavorable del candidato.
3. **Servicio de valor para un usuario.** El responsable de mantenimiento compara escenarios, decide cuándo revisar y conserva motivo, equipo y hallazgo. La prueba de roles comprueba el circuito por HTTP y el ensayo de programación comprueba el vínculo al equipo.
4. **Otra máquina.** GitHub Actions reconstruye los contenedores en Linux. El ensayo aislado de piloto exige certificado de cliente y prueba el rechazo de una consulta sin él. Los procedimientos permiten repetir ambas comprobaciones.
5. **Trazabilidad.** Empezar por una decisión de la [tabla de asignación](../docs/asignacion.md), localizar los REQ afectados en el CSV y repetir su caso. Para una revisión inversa, filtrar por el nombre del componente o del caso y recuperar las capacidades de origen.

## Evidencia pendiente de campo

El [dictamen sobre el uso de ASC-01 en mantenimiento](Dictamen_piloto.md) reúne la revisión documental del panel y la decisión de aceptación de los dos requisitos de campo.

Para REQ-0023 se necesitan recuentos de averías, ciclos y alertas investigadas en dos periodos comparables. Para REQ-0024 se necesitan mediciones simultáneas del instrumento y una referencia independiente. El [comparador de campo](../campo.py) y el [protocolo de aceptación](../docs/verificacion.md) permiten incorporar los datos sin recalificar una simulación como medida física.

Para la campaña, utilizar las [plantillas de recogida y los comandos de comprobación](../plantillas/README.md). El contraste externo del CONOPS dispone de un acta para registrar tareas observadas y cambios acordados.

[Contraste con ascensores reales](../evidencia/comparacion_publica/README.md). Incluye seis meses de registros públicos de la MTA y resultados instrumentales publicados para tres edificios de Columbia. Se documentan por separado de la aceptación del piloto.

La [campaña simulada de dos trimestres](../evidencia/campana_simulada/README.md) ejercita REQ-0023 y REQ-0024 con partes, exposición diaria y mediciones pareadas descargables. El clasificador anticipó 5 de 11 fallos potenciales y el comparador detectó los 30 segundos de deriva inyectados.

La [comparación de reglas de tracción](../evidencia/comparacion_traccion/README.md) reserva un segundo año sintético para evaluar el diagnóstico operativo y dos alternativas. La última página del informe de verificación reúne resultados, procedencia y decisiones.
