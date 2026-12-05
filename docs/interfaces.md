# Especificación de interfaces
## IF-01. Pasarela de adquisición
El productor es el único escritor de telemetría y posee ASC_INGESTA. El consumidor es POST /api/lotes. En el laboratorio ambos se comunican por HTTP sobre la red de Compose. La respuesta llega después de la confirmación SQLite. En otro equipo se usará túnel SSH o terminación TLS y control de acceso de red antes de compartir el servicio. El prototipo se publica por defecto en el bucle local.
El encabezado Authorization lleva Bearer seguido de la clave. Content-Type es application/json y Content-Length delimita el cuerpo (hasta 600.000 bytes). El siguiente mensaje válido ilustra una captura parcial. Produce un aviso de cobertura. Para construir un lote nominal usar generar(900).
```json
{"activo":"ASC-01","version":2,"inicio":900,"muestras":[[0,{"motor.corriente":[11.8,0,0],"cabina.posicion":[0,0,0]}],[1,{"motor.corriente":[11.9,0,0]}]]}
```
inicio expresa segundos Unix UTC, divisible por 900. Cada desplazamiento entero crece estrictamente entre 0 y 899. La marca temporal de una lectura es inicio + desplazamiento. Un reloj físico deberá sincronizarse con la referencia del edificio y documentar su desfase. En el simulador todos los canales comparten exactamente la misma base de tiempo.

## IF-01. Catálogo de tags y coherencia
|Identificador / nodo|Tipo y unidad|Rango admisible|Periodo|Consumidor|
|---|---|---|---|---|
|motor.vibracion / motor|Real, mm/s RMS|0 a 25|1 s|P95, diagnóstico y escenario|
|motor.corriente / motor|Real, A|0 a 45|1 s|P95 y diagnóstico|
|motor.temperatura / motor|Real, °C|-10 a 110|5 s|Media de ventana|
|cabina.posicion / cabina|Real, m|0 a 15|5 s|Última posición válida en alzado|
|puerta.ciclos / puerta|Contador, ciclos|0 a 10.000.000|5 s|Incremento por ventana|
Tabla 5. Tags de lectura. El origen es el mismo identificador en el objeto del simulador. El catálogo CANALES de activo.py gobierna la aceptación. Ningún tag admite escritura desde el panel.
La versión 2 transporta [V,Q,K]. Q=0 indica comunicación correcta y Q=1 un fallo. K=0 indica coherencia, K=10 fallo de instrumento o contador fraccionario, K=20 valor inferior al mínimo y K=30 superior al máximo. El borde comprueba los límites aunque el instrumento declare K=0. Un contador decreciente suspende el diagnóstico de toda la ventana. Los lotes históricos de versión 1 mantienen su codificación original [V,validez], con 1 para válido. Una muestra válida aporta una unidad al numerador de su canal. Si se esperan 180 muestras y faltan 9 se alcanza exactamente 95 % y puede hacerse diagnóstico. Si faltan 10 el modelo se inhibe. Un valor omitido nunca se rellena con cero.
Una trama imposible (p. ej., muestra lenta en segundo 1, fecha duplicada, NaN o tag desconocido) produce 400. La clave equivocada produce 403. El primer envío válido produce 201 y su repetición 200. Alterar la captura de un inicio ya aceptado produce 409. Escribir un comunicado de corrección fuera de banda conserva el dato anterior para auditoría.

## IF-02. Consulta del puesto de mantenimiento
|Recurso GET|Contenido y alcance|Consumidor|
|---|---|---|
|/salud|Identidad y disponibilidad del servicio|Comprobación de Compose|
|/api/estado|Hasta 96 ventanas y 96 órdenes, más última recepción y enlace|Panel con sondeo cada 2 s|
|/maqueta.gltf|Escena glTF autocontenida, geometría y metadatos|Alzado del panel y visor externo|
|/api/puerta|466 observaciones, predicciones y métricas de calibración/prueba|Gráfico histórico independiente|
Tabla 6. Consulta en red de laboratorio. El histórico completo reside en SQLite. El sondeo limita la complejidad de reconexión. A 20 navegadores genera unas diez consultas de estado por segundo. Antes de aumentar la concurrencia se necesita medir latencia y volumen de respuesta.
El estado incluye escenarios.base.riesgo, horas y prioridad. Si escenarios es un objeto vacío, el cliente muestra el motivo del bloqueo y oculta los plazos. ultima_muestra puede ser nula. recibido usa el reloj del servidor. El cliente puede fijar una ventana pasada. Al comenzar una nota se fija la selección para asociar la orden al diagnóstico consultado.

## IF-02. Órdenes e histórico
POST /api/ordenes y POST /api/cierres aceptan el mismo cuerpo. Ejemplo: {"inicio":900,"texto":"Inspeccionar fijación del motor en la visita programada"}. La credencial ASC_OPERADOR autoriza ambas rutas. Una respuesta 201 confirma la escritura. Un texto vacío o mayor de 500 caracteres genera 400. Un cierre repetido o sin expediente abierto genera 409.
La clave primaria de orden es el inicio. La apertura conserva nota y hora del servidor. El cierre añade el hallazgo y una segunda hora. Para recuperar un registro antiguo se consulta una copia consistente de la base. Ejemplo SQL: SELECT inicio, nota, hallazgo FROM ordenes ORDER BY inicio DESC LIMIT 10. Las fechas en segundos UTC evitan ambigüedad durante cambios de hora.
El acceso de lectura del laboratorio está abierto a quien alcanza el puerto local. Las dos credenciales distinguen roles, sin identidad individual. Para explotación multiusuario se necesitarían cuentas individuales, autenticación de lectura y registro de quién actuó. El administrador gestiona volumen, secretos y copias fuera del servicio HTTP.

## IF-03. Campaña histórica de puerta
La fuente original es un CSV con separador punto y coma y tres columnas ball-bearing, humidity y vibration. La cadencia declarada es 4 Hz. La secuencia carece de tiempos absolutos, por lo que su eje es minuto relativo. Las magnitudes son revoluciones del rodamiento, porcentaje de humedad y dB de vibración. No hay identificadores de avería ni correspondencia temporal con ASC-01.
El adaptador puerta.py convierte cada grupo consecutivo de 240 filas en una mediana por canal. Conserva el orden incluso cuando una celda contiene texto. Se excluyen 5.777 celdas no numéricas y las últimas 161 filas que no cubren un minuto. El archivo resultante contiene 466 minutos completos. El JSON de resultados fija la huella, parámetros y métricas. El campo predicho[0] vale null porque falta una observación anterior.
Para sustituir la campaña se versionan por separado CSV reducido y resultado. Un cambio de frecuencia requiere adaptar el tamaño de bloque y repetir la validación. La serie de puerta se consulta como referencia del componente. La tracción del ascensor recibe señales en mm/s y nunca ingiere los dB del fichero público.

## Anexo de consulta histórica
GET /api/telemetria?inicio=900 devuelve lote completo y huella SHA-256. GET /api/exportar.csv?inicio=900 devuelve el mismo lote en formato largo (utc,tag,valor,q,k en v2; utc,tag,valor,q en v1). Una ventana completa genera 2.340 registros más cabecera. La hora se expresa en segundos UTC. Sirve también para preparar el fichero de medidas del comparador externo. La clave debe existir en el histórico incluso si la ventana ha salido de las últimas 96 que ofrece el panel. El servicio responde 400 para un argumento inválido y 404 para una fecha desconocida.
El gráfico del panel permite elegir uno de los cinco instrumentos y muestra las observaciones con comunicación correcta. Los huecos interrumpen la curva. El indicador de cobertura añade el control de coherencia física que usa el diagnóstico. El CSV conserva incluso las lecturas con problemas de comunicación para investigación.
