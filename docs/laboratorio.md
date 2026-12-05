# Cuaderno de laboratorio y análisis de resultados
## 1. Reconstruir un cuarto de hora
Ejecutar desde la raíz en una terminal con Python. El inicio 900 equivale a 00:15 UTC del 1 de enero de 1970 y sirve únicamente como identificador reproducible. En operación la pasarela parte de la fecha del host.
```sh
python -c "from activo import generar; x=generar(900); print(x['muestras'][:2])"
python -c "from activo import generar; from diagnostico import resumir; print(resumir(generar(900))['escenarios']['base'])"
```
Comparar los dos primeros instantes. El primero lleva los cinco canales. El segundo lleva corriente y vibración. Cada muestra de vibración ya expresa RMS: calcular de nuevo una raíz cuadrática sobre el conjunto mezclaría el significado de la señal del instrumento con el de la agregación temporal. El diagnóstico usa P95 para recoger el esfuerzo de marcha entre intervalos de reposo.
El resumen base debe recuperar 14 ciclos entre primera y última lectura de contador. La instalación simula un viaje por minuto. Diferenciar 15 viajes que tocan el intervalo y 14 incrementos observados evita inventar un valor de contador anterior. Para contabilización comercial de tráfico se necesitaría continuidad entre ventanas y registro de eventos de puerta.

## 2. Acotar la pérdida tolerada
```sh
python ensayos.py
python -c "import json; d=json.load(open('evidencia/ensayos.json',encoding='utf8')); print(d['calidad'])"
```
Quitar 9 de las 180 temperaturas produce cobertura 0,95 y conserva inferencia. Quitar 10 produce 0,9444 y la bloquea. La misma cantidad de pérdidas en una señal rápida representa una fracción menor. Exigir cobertura por canal impide que la corriente, más abundante, oculte una sonda térmica ausente.
El bloqueo se calcula antes de generar escenarios. Para verificarlo se prueba tanto una captura vacía como una parcialmente recibida. En una instalación real habría que añadir una regla sobre el mayor hueco continuo: nueve muestras contiguas ocultan más de cuarenta segundos de evolución térmica aunque se cumpla la cobertura total.

## 3. Medir el coste de transporte
Una captura nominal de inicio 900 ocupa 76.878 bytes al serializar el cuerpo compacto. Con 96 ventanas al día son aproximadamente 7,38 MB diarios de contenido y 664 MB por 90 días sin compresión. El tráfico transmitido por la pasarela incluye además espacios de JSON y cabeceras. SQLite añade índices y resúmenes. El volumen medido aquí es una cota orientativa del contenido, insuficiente para fijar por sí sola el tamaño de disco.
En un piloto mantener un día de capturas a cadencia normal y registrar el tamaño antes y después de copia. Estimar crecimiento con y sin cortes y reservar margen para efectuar restauraciones. El modo acelerado genera 450 ventanas por hora de pared. Detenerlo después de la demostración evita que se confundan los volúmenes del laboratorio con tráfico residencial real.

## 4. Contrastar la prioridad con el coste de error
El umbral define qué perfiles originan una visita urgente. Bajar el umbral de 0,75 a 0,35 recupera 80 casos positivos adicionales en la prueba sintética. También añade 57 falsos positivos. Si interesa detectar incidencias sin perder tantas, el coste por omisión y la capacidad del equipo de mantenimiento deben cuantificarse antes de elegir el punto de operación.
|Umbral|Verdaderos positivos|Falsos positivos|Omisiones|Sensibilidad|
|---|---|---|---|---|
|0,25|333|98|38|89,76 %|
|0,35|317|74|54|85,44 %|
|0,50|299|43|72|80,59 %|
|0,65|271|26|100|73,05 %|
|0,75|237|17|134|63,88 %|
|0,90|185|3|186|49,87 %|
Tabla 12. Barrido en 2.000 perfiles de prueba. Fuente: ensayos.py. Los plazos de rutina y preferente permiten tratar por separado los perfiles que quedan debajo de la urgencia.

## 5. Localizar el peor error observado
El peor salto ocurre entre los minutos relativos 332 y 333. El sensor pasa de 69,4105 a 6,964 dB. El modelo, condicionado por el valor anterior, estima 66,308 dB. El segundo salto destacado, en el minuto 350, cambia de 3,12 a 30,055 dB. Un pronóstico continuo con un solo retardo no puede anticipar ambos eventos sin una entrada adicional.
El error absoluto mediano del tramo reservado es 0,975 dB. Excluir únicamente el mayor residuo reduciría el MAE de 1,863 a 1,447 dB. El resultado oficial conserva todas las observaciones válidas. Este análisis de sensibilidad explica por qué RMSE y MAE difieren y por qué convendría registrar el momento de apertura de puerta en otra campaña. Los cambios bruscos carecen de etiquetas que permitan atribuirlos a una avería.

## 6. Recuperar una decisión desde evidencia primaria
Seleccionar un cuarto de hora válido, abrir una orden y cerrarla con un hallazgo. Anotar la fecha UTC mostrada. En un desarrollo local ejecutar:
```sh
python archivo.py var/asc.sqlite copias/ensayo.sqlite
python -c "import sqlite3; d=sqlite3.connect('copias/ensayo.sqlite'); print(d.execute('SELECT inicio,nota,hallazgo FROM ordenes ORDER BY apertura DESC LIMIT 1').fetchone())"
```
La clave inicio enlaza el hallazgo con el JSON de captura en lotes. La huella corresponde al JSON canónico, que ordena las claves y omite espacios. La misma captura con otro orden superficial de campos se considera el mismo lote. Para contrastar el modelo antiguo, recuperar también el commit de software usado en esa sesión.

## 7. Ensayar una interrupción de red
Detener solo la pasarela con docker compose stop pasarela. Mantener el panel abierto al menos 16 segundos y observar el estado del enlace. La última ventana permanece en el histórico. Reanudar con docker compose start pasarela y comprobar que el nuevo inicio supera al anterior. El proceso conserva el mismo volumen de plataforma, por lo que las órdenes previas siguen disponibles.
Comparar con el tercer lote del ciclo de demostración: en ese caso el emisor sí envía una ventana pero carece de observaciones. El sistema puede atribuir el problema al origen de las muestras mientras mantiene evidencia de que funciona el transporte.

## 8. Preparar la aceptación del edificio
Solicitar los planos, ficha técnica y partes que el borrador identifica como disponibles. Registrar responsable y fecha de cada entrega. Elegir un periodo base y un periodo piloto con ocupación comparable. Antes de conocer el resultado, acordar cómo se agrupan reaperturas de un mismo parte, qué cuenta como parada imprevista y cómo se documentan órdenes sin hallazgo.
Una muestra de campo recogerá UTC, tag, valor, identificación del instrumento y condición de carga. El comparador recibe dos exportaciones con las tres primeras columnas y el resto se archiva como metadatos de campaña. Separar los datos para calibración de los usados en aceptación. Informar el número de lecturas pareadas y el error por canal. En una referencia cero hay que acordar la tolerancia absoluta según la resolución disponible.
