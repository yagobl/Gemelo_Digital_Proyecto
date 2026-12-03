# Diseño del sistema ASC-01
## 1. Alcance y configuración
La unidad de decisión es un cuarto de hora de un ascensor residencial eléctrico de seis paradas. ASC-01 identifica una instalación virtual. El ordenador que ejecuta la pasarela puede ser distinto del que almacena el histórico. El operador necesita un navegador y acceso a la plataforma. Todo el recorrido de demostración funciona en una red privada sin cuentas en servicios externos.
El borrador contempla resúmenes hacia la nube. Para el piloto el histórico permanece en el borde: la recomendación y su consulta deben seguir disponibles aunque el edificio pierda Internet. Las copias verificadas constituyen la salida para análisis fuera del edificio. El contrato permite conectar más adelante una pasarela industrial sin cambiar el panel.

## 2. Documentos de referencia y configuración controlada
El borrador S01 fija usuarios, frecuencia de decisión, escenarios y tolerancia. La guía UIE define los nueve pasos y el contenido del diseño en su anexo 10.4. La rúbrica fija la evidencia evaluable. El contrato implementado está en activo.py, el catálogo se reproduce en la especificación de interfaces. La revisión del conjunto se identifica por el SHA del repositorio. La referencia empírica de puerta tiene su propio identificador de fuente y su propia huella.

## 3. Decisiones de diseño
|Decisión|Alternativa considerada|Consecuencia verificable|
|---|---|---|
|HTTP por lote de 900 s|Publicación individual MQTT|Un acuse confirma una unidad de decisión y simplifica los reintentos. La latencia mínima pasa a ser una ventana.|
|SQLite con WAL|Servidor PostgreSQL|Instalación autónoma y copia consistente con lectores activos. Hay un único escritor cada vez.|
|Registro crudo y resumen en una transacción|Guardar solo agregados|Se puede recalcular un indicador y explicar una decisión antigua. Aumenta la ocupación.|
|Procesamiento en el borde|Servicio de inferencia remoto|El piloto funciona sin Internet. Las actualizaciones del modelo requieren desplegar una nueva revisión.|
|Clasificador gaussiano|Red profunda|Cuatro rasgos, hipótesis explícitas y ejecución en CPU. Si hay correlación cambia la calibración del riesgo.|
|Credenciales separadas|Una clave común|Una pasarela comprometida pierde la capacidad de abrir y cerrar órdenes con su propia clave.|
Tabla 2. Decisiones del diseño y sus costes. Fuente: implementación ASC-01.

## 4. Arquitectura física y lógica
|Capa|Elemento físico previsto|Elemento construido y responsabilidad|
|---|---|---|
|1 Activo|Cabina, guías, puertas, tracción y captadores|activo.py genera trayectorias y señales de un activo virtual.|
|2 Conectividad|Pasarela en el edificio|pasarela.py agrupa, transmite, espera acuse y reintenta un lote.|
|3 Datos|Disco del servidor de borde|archivo.py mantiene crudo, huella, estado y órdenes.|
|4 Modelos|CPU en el borde|diagnostico.py agrega señales y calcula tres escenarios. puerta.py evalúa una campaña histórica.|
|5 Servicio|Proceso de aplicación|servidor.py publica histórico, activo y órdenes con permisos distintos.|
|6 Interfaz|Navegador del mantenedor|panel.html consulta ventanas, proyecta los nodos glTF y registra intervenciones.|
Tabla 3. Asignación hardware/software. En laboratorio las capas 1 y 2 comparten contenedor. Las capas 3 a 5 comparten otro. El navegador corre fuera de ambos.

## 5. Concepto de ejecución
Al arrancar, la plataforma crea las tablas si faltan y publica salud. Compose espera esa señal antes de levantar la pasarela. La pasarela consulta la última ventana y avanza su tiempo lógico 900 s por publicación. Puede fijarse una época inicial con --inicio para repetir una captura concreta. Una vuelta de demostración dura unos 32 s de reloj de pared. No se debe comparar una fecha futura del simulador con la hora actual para diagnosticar el enlace.
Tras validar el contrato, el servidor obtiene un bloqueo de escritura, busca la clave del lote y compara la huella. Un lote nuevo se almacena, se resume y se confirma. Una excepción revierte la transacción completa. Un corte entre confirmación y recepción del acuse causa un reenvío: si coincide la huella, el servidor devuelve éxito sin abrir una segunda ventana.
El estado de comunicación usa el tiempo de recepción. Cada cliente consulta el servicio cada dos segundos. El estado del instrumento usa por separado el reloj UTC lógico, la calidad Q y la coherencia de los valores. Por eso puede aparecer una pasarela en línea mientras el simulador declara una ventana completa sin lecturas.

## 6. Interfaces internas y externas
Las interfaces externas son la entrada de la pasarela, el puesto de mantenimiento y el fichero de campaña de puerta. Cada una tiene un solo punto de entrada. La base guarda la captura JSON canónica antes del diagnóstico. El modelo recibe un diccionario ya validado y devuelve un resumen JSON independiente del transporte. El mismo código de inferencia se usa para la ventana base y para ambos escenarios.
En la dirección de retorno el servidor acepta texto de decisión y hallazgo asociado a una ventana. Las notas se incorporan al DOM como texto. El sistema carece de una interfaz para variar consignas del motor, abrir puertas o puentear protecciones. La puesta en inspección corresponde al mantenedor del activo real.

## 7. Asignación de requisitos y dimensión
La tabla de requisitos identifica componente, capacidad y caso de prueba para cada obligación. Para auditar una capacidad, localizar su código C1 a C6, seguir los casos de prueba y abrir el resultado en el informe. Para revisar un cambio en el servidor, buscar las filas de plataforma, servicio y órdenes y repetir también la prueba de roles con HTTP.
Dos tags a 1 Hz y tres a 0,2 Hz generan 2.340 lecturas por ventana. Son 224.640 lecturas diarias a velocidad real. A escala de demostración, el reloj genera datos unas 112 veces más deprisa. La pantalla limita la consulta a 96 ventanas. El disco conserva todas hasta que administración aplique su política de archivo. Dimensionar con el tamaño real de la base tras un día de prueba, multiplicar por los días de retención y reservar espacio para copia y WAL.

## 8. Modos de fallo, límites y terminología
|Fallo|Observable|Respuesta y recuperación|
|---|---|---|
|Sensor saturado|Valor supera el rango|Excluir lectura de ese canal, conservar crudo y evaluar cobertura.|
|Contador retrocede|Dos lecturas válidas decrecientes|Suspender inferencia de esa ventana; revisar cambio de contador.|
|Pasarela apagada|Edad de recepción llega a 16 s en demo|Mostrar sin enlace. Reiniciar productor y comprobar una ventana fresca.|
|Llegada repetida|Mismo inicio y misma huella|Responder 200 sin sustituir el registro.|
|Revisión concurrente|Ya existe expediente|Responder 409 y consultar el histórico antes de repetir.|
Tabla 4. Análisis funcional de incidencias. WAL significa registro previo de escritura. UTC es la escala de tiempo común. P95 es el percentil 95 por rango más próximo. RMS es la magnitud eficaz suministrada por el sensor virtual de vibración. La medición externa de puerta usa dB y tiene una cadena de medida distinta.
