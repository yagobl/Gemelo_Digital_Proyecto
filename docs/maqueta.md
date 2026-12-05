# Maqueta digital y control de configuración
## Estructura construida
El fichero maqueta.gltf contiene una escena autocontenida en metros con eje Y vertical. Una malla indexada de ocho vértices y doce triángulos se reutiliza en cinco piezas. Las escalas y traslaciones de los nodos determinan su geometría final. El buffer binario está embebido en una URI de datos. El visor puede distribuirse sin un segundo fichero de texturas o geometría.
|Elemento|Padre|Identificación as-built|Función y dimensiones|
|---|---|---|---|
|ASC-01|Raíz|Activo virtual LAB-1|Marco de referencia del edificio|
|guia y guia_derecha|ASC-01|SIM-G01 y SIM-G02|Perfiles verticales de 17 m separados 2,6 m|
|motor|ASC-01|SIM-M01|Bloque de tracción a cota 18 m con tres tags|
|conjunto_movil|ASC-01|Subconjunto virtual|Marco compartido para ascenso y descenso|
|cabina|conjunto_movil|SIM-C01|1,8 × 2,1 × 1,4 m. Posición desde la base|
|puerta|conjunto_movil|SIM-P01|Panel de 1,45 × 1,85 × 0,06 m, contador de ciclos|
Tabla 7. Inventario de escena. Fuente: maqueta.py. Dimensiones de laboratorio. No se dispone de números de serie, firmware ni certificados de una máquina instalada. La revisión LAB-1 y el commit identifican el generador y los sensores virtuales.
## Uso en mantenimiento
Al abrir una orden, archivo.py resuelve el nodo recomendado contra el glTF instalado y guarda su serie y revisión en el expediente. El histórico mantiene esa identificación incluso después de una sustitución. Las órdenes anteriores a esta ampliación muestran equipo sin registrar. El panel carga el fichero servido y recorre los nodos con geometría. Proyecta el alzado usando su traslación y escala. Al conjunto móvil le suma la última posición válida de la ventana seleccionada. Cuando la posición es desconocida, desaparece el conjunto móvil y aparece una indicación textual. La etiqueta de cada órgano sensor incorpora su serie virtual, lo que permite identificar la pieza al abrir la orden.
Para auditar el enlace, buscar motor en nodes y abrir extras.tags. Las tres claves coinciden con el catálogo de adquisición. El ensayo maqueta regenera la estructura esperada y exige que las cinco señales aparezcan exactamente una vez. Un cambio de nombre en el simulador obliga a revisar también la documentación y el visor.
## Sustitución por la configuración instalada
Antes del piloto, levantar cotas de plantas, escala, orientación y origen del encoder. Registrar foto de placa o ficha técnica, número de serie, firmware, fecha de calibración y responsable por instrumento. Contrastar la posición inferior, superior y una intermedia. Archivar el glTF anterior, sustituir metadatos y repetir la prueba de asociación y la comparación física del 5 %. A partir de ese momento una sustitución de motor, sensor o relación de transmisión abre una nueva revisión de configuración.
