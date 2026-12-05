# Manual de integración por sistema externo
## A1. Alta y sincronización de un productor
El identificador del equipo se asigna al dar de alta la instalación. Una pasarela que publique ASC-02 en esta plataforma debe recibir un rechazo. La versión 2 del contrato usa una única serie temporal por activo. Las fechas son enteros UTC y se alinean antes de agrupar señales; la zona horaria del navegador afecta únicamente a cómo se presentan al usuario.
Para integrar otro productor, tome 15 minutos completos de captura y ordene las filas por instante de adquisición. Convierta cada instante a desplazamiento desde el comienzo de la ventana. Si dos dispositivos leen el mismo segundo, combine sus tags en un único objeto. Si dos dispositivos pretenden publicar el mismo tag para ese instante, resuelva primero cuál es la fuente de referencia. El contrato rechaza desplazamientos duplicados.
La cadencia se verifica en la frontera: el segundo 895 admite posición y temperatura, el 899 solo los canales rápidos. El segundo 900 pertenece a la ventana siguiente. Esta regla evita contar dos veces el mismo dato al concatenar capturas.
## A2. Casos de prueba del mensaje
|Caso de integración|Ejemplo|Respuesta esperada|
|---|---|---|
|Fecha desalineada|inicio 901|400, corregir el reloj o el empaquetado|
|Lectura lenta fuera de fase|cabina.posicion en segundo 1|400, revisar temporización|
|Etiqueta desconocida|motor.rpm|400, revisar diccionario o introducir una versión nueva|
|Valor imposible en trama válida|motor.corriente de 70 A con Q=0|201, registro crudo conservado y lectura excluida del modelo|
|Escritura repetida|mismo inicio y misma huella|200, conservar el resultado anterior|
Tabla 16. Oráculo del integrador de pasarela. El cuarto caso distingue los problemas de formato de los problemas del instrumento. Conservar una lectura físicamente sospechosa permite estudiar la saturación después.
## A3. Disponibilidad, reenvío y discrepancias
El productor espera respuesta hasta diez segundos. Ante fallo de red o error de servidor retiene el objeto de petición y vuelve a enviarlo tras dos segundos. Cuando el servidor confirma la recepción, el productor avanza su índice. Un rechazo 4xx interrumpe el proceso y deja el diagnóstico del problema al operador.
El modelo de fiabilidad supone que la pasarela está viva durante el reintento. El simulador puede reconstruir un lote a partir del instante y la condición inyectada. Una pasarela de sensores reales necesitaría una cola persistente local para sobrevivir a pérdida de alimentación. Esta diferencia importa en la transición del laboratorio al edificio.
Restablecer el reloj por defecto lee la última ventana confirmada al arrancar. Una repetición con --inicio da control exacto sobre el ensayo. Se admite importar un hueco antiguo por su identificación temporal; el orden del histórico se determina por fecha de adquisición.
## B1. Permisos y estados de una orden
|Estado previo|Acción|Estado posterior|Acuse|
|---|---|---|---|
|Diagnóstico válido sin expediente|Abrir con texto y fecha opcional|Orden abierta|201|
|Ventana sin evidencia|Abrir|Sin expediente|400|
|Orden abierta|Otra apertura|Abierta original|409|
|Orden abierta|Registrar hallazgo|Orden cerrada y fechada|201|
|Orden cerrada|Volver a cerrar|Cerrada original|409|
Tabla 17. Máquina de estados del lazo humano. Una credencial incorrecta interrumpe la operación antes de leer el cuerpo. Abrir la orden no modifica la trayectoria del ascensor. La planificación pertenece al responsable del turno.
## B2. Programación y navegación histórica
La fecha prevista es un entero Unix UTC. Si se omite, el servicio suma el plazo recomendado al fin de la ventana. El formulario permite introducir otro momento expresado en UTC y rechaza una visita anterior al fin de ventana. Una base de una revisión anterior recibe la columna prevista al arrancar. Las órdenes existentes conservan apertura y hallazgo.
Para consultar el flujo sin navegador, ejecutar el siguiente comando mientras la plataforma está en marcha.
```sh
python -c "import json,urllib.request as u; d=json.load(u.urlopen('http://127.0.0.1:8080/api/estado')); print(d['enlace'],len(d['ventanas']),len(d['ordenes']))"
```
El sondeo del panel sigue la última ventana hasta que el usuario fija una selección o comienza a editar una visita. Después del cierre, volver a la opción Seguir en directo para observar el próximo ciclo.
## B3. Diagnóstico de una intervención dudosa
Si desaparece la conexión tras pulsar Abrir, consultar primero el histórico antes de repetir. La fecha de la ventana y el texto permiten reconciliar la respuesta perdida. Un 409 puede indicar que la primera operación se confirmó correctamente. Una apertura sobre una ventana que entró sin datos requiere revisar primero la instrumentación.
El estado del navegador es transitorio. La persistencia se verifica abriendo otra sesión y consultando de nuevo la API. Para una auditoría conservar base, identificación del despliegue y hora de extracción. Los secretos van en cabeceras y no se anotan en las órdenes.
## C1. Adquisición y contrato de la fuente de puerta
La campaña publica humedad, indicación de rodamiento y vibración. Cada canal deriva de un instrumento distinto de la instrumentación del motor virtual. La cadencia publicada es de cuatro muestras por segundo. El integrador debe preservar los separadores originales y el orden del fichero, evitando programas que conviertan valores a fechas.
La revisión de origen fijada identifica el contenido descargado. La huella del CSV se calcula después de normalizar finales de línea a LF para que una copia de Git en Windows y otra en Linux sean comparables. Los valores publicados se procesan con punto decimal independientemente del idioma del sistema.
## C2. Calidad y reconstrucción del minuto relativo
El bloque k contiene los índices 240k hasta 240k+239. Se calcula una mediana independiente para cada columna usando los números disponibles. Una celda no numérica se excluye solo de su canal. Su fila conserva la posición original. Eliminar toda la fila desplazaría los límites de los bloques restantes y alteraría el tiempo.
El fichero deriva 466 bloques de 112.001 filas. Se consumen 111.840 muestras, quedan 161 al final. Para cada canal el integrador conserva la unidad declarada en origen. El número de dB por sí solo no permite convertir la indicación a mm/s RMS sin conocer referencia y cadena de adquisición.
## C3. Consumo por el servicio y compatibilidad
La respuesta de /api/puerta dispone de observado, predicho e informe. Ambas listas se alinean por índice. El primer valor predicho es nulo porque el modelo necesita un retardo. El gráfico incluye el ajuste y la prueba, pero las métricas solo usan los pares del tramo de prueba. Esto permite examinar discontinuidades sin confundir el periodo mostrado con el evaluado.
Un cambio de proveedor requiere comprobar frecuencia, unidad de medida, significado del canal, posición de montaje y condiciones de uso. Si la nueva fuente incluye eventos de puerta, conservarlos en una revisión nueva del adaptador. Validar por sesiones y edificios y repetir la comparación contra persistencia antes de promover otro modelo.
