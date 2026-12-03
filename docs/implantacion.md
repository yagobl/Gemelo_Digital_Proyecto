# Implantación del piloto en un edificio
## Responsabilidades y puntos de aceptación
El administrador de la finca aprueba el objetivo de disponibilidad y facilita la ventana de instalación. El mantenedor autoriza la instrumentación, conserva la autoridad sobre el ascensor y valida cada hallazgo. Ingeniería de datos responde del contrato, de la continuidad temporal y de poder reconstruir la recomendación. El responsable de turno acepta o pospone la visita según la información del piloto.
|Puerta de aceptación|Quién decide|Evidencia necesaria|Acción si falla|
|---|---|---|---|
|Definición del servicio|Responsable de turno|Entrevista sobre una alarma, un corte de datos y un cierre|Revisar el vocabulario de la recomendación|
|Alta del activo|Mantenedor|Planos, identificación real, calibración y señales autorizadas|Mantener simulador como fuente|
|Comparabilidad de lecturas|Instrumentación|Pares simultáneos con referencia y resultado de campo.py|Revisar escala, periodo y montaje|
|Uso del riesgo en planificación|Ingeniería y mantenimiento|Partes confirmados, evaluación temporal y coste de error|Continuar en observación|
|Balance trimestral|Responsable de explotación|Ciclos, averías, visitas y avisos pendientes|Ampliar observación y documentar el sesgo|
Tabla 14. Secuencia de aceptación de campo propuesta. Cada puerta exige la salida de la etapa anterior. Registrar quien acepta y qué revisión se ha evaluado.

## Inventario de datos y procedencia
|Dato|Origen previsto|Disponibilidad en entrega|Uso autorizado por el diseño|
|---|---|---|---|
|Planos, potencia y número de paradas|Manual y planos citados en S01|Solo supuestos del laboratorio|Configurar geometría tras verificarlos|
|Partes de avería e intervenciones|Mantenedor|Pendientes de aportar|Etiquetar fallo en horizonte y evaluar objetivos|
|Calendario y ocupación|Gestión del edificio|Escenario de incremento parametrizado|Comparar ventanas de exposición semejante|
|Temperatura exterior|Fuente ambiental opcional|Sin ingesta en esta versión|Variable futura para explicar estacionalidad|
|Tracción y posición|Cinco canales virtuales|Captura automática|Demostración, desarrollo y ensayos controlados|
|Vibración de puerta|Campaña pública de Huawei|466 minutos reducidos y fuente fijada|Evaluación histórica independiente|
Tabla 15. Inventario de disponibilidad. Un dato mencionado por el borrador necesita entrega y verificación antes de alimentar un modelo físico instalado.

## Procedimiento para contrastar el CONOPS con otra persona
Entregar a un mantenedor el panel, una credencial de laboratorio y un objetivo: encontrar una ventana que justifique adelantar la revisión, programarla y registrar el hallazgo. Cronometrar desde la primera lectura. Pedir después que distinga dos estados: pasarela desconectada y pasarela conectada con lecturas insuficientes.
Registrar fecha, papel del participante, commit probado, tareas concluidas, errores de interpretación y palabras que resultaron ambiguas. Recoger una frase del participante con su consentimiento. Si confunde los dB de la puerta externa con la vibración RMS del motor, revisar títulos y unidades y repetir la tarea. Esta es la pauta de entrevista. No consta una entrevista realizada.

## Política de etiquetado y separación temporal
Para cada ventana con cobertura suficiente calcular un horizonte (fin de ventana, fin + 24 h]. Etiquetar positiva cuando un parte confirmado de tracción inicia en ese intervalo. Si el activo estuvo fuera de servicio o falta seguimiento hasta el fin del horizonte, marcar censurada. Dos ventanas anteriores a una misma avería comparten información: para evaluar por evento, agruparlas por parte y contar una única detección.
Separar entrenamiento y prueba por fecha. Entre ambas particiones reservar al menos 24 horas para que una avería futura no etiquete ejemplos de ambos lados. Informar prevalencia, distribución de cargas y forma de tratar las órdenes preventivas que pudieron evitar un fallo. El diagnóstico sintético carece de base para estimar ese efecto contrafactual.

## Impacto operativo y decisión económica
Comparar el coste esperado de intervenir con el coste esperado de omitir una avería. Si una visita cuesta V y una parada cuesta P, la regla simple p·P > V indica cuándo investigar, siempre que la visita pueda evitar la pérdida y p esté calibrada en ese edificio. Si la intervención solo evita una fracción e del daño, el beneficio esperado pasa a e·p·P. Los importes y eficacia requieren evidencia local.
Un umbral muy exigente reduce visitas y deja sin detectar parte de las averías. En el ensayo sintético, el umbral 0,90 omite 186 de 371 perfiles positivos. Usar esa cifra para discutir el compromiso; no convertirla directamente en horas de indisponibilidad de una comunidad.

## Riesgos de integración y plan de retirada
Primero ejecutar en paralelo con el mantenimiento ordinario. Las órdenes del piloto se marcan como recomendaciones hasta que el responsable autorice su incorporación. Tras una reparación importante, congelar el modelo anterior, recoger nuevas referencias y comparar errores y calibración antes de promover otro modelo.
Si el piloto degrada la planificación, detener la pasarela y conservar histórico, partes y versión. El mantenedor retoma su calendario habitual. La ausencia de una salida de mando hacia la maniobra garantiza que el programa no sea requisito para que el ascensor preste servicio.
