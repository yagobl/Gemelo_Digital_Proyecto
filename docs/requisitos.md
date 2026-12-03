# Especificación de requisitos · ASC-01

Cada fila es una ficha del anexo 10.1. El código de capacidad remite al CONOPS. La columna de prueba enlaza en ambos sentidos con el identificador de caso en la matriz de verificación. Estado inicial: propuesto para campo y aprobado para construcción en laboratorio. El resultado vigente se recoge en el informe de pruebas.

|ID|Origen|Componente|Obligación verificable|Prioridad|Método y lugar|Caso|
|---|---|---|---|---|---|---|
|REQ-0001|C1|activo|Emitirá 900 muestras rápidas y 180 lentas por cuarto de hora.|Imprescindible|Prueba en laboratorio|cadencias|
|REQ-0002|C1|activo|Mantendrá la posición en el intervalo cerrado de 0 a 15 m.|Imprescindible|Prueba en laboratorio|recorrido|
|REQ-0003|C1|pasarela|Fechará cada lote en UTC sobre una frontera de 900 s.|Imprescindible|Prueba en laboratorio|contrato|
|REQ-0004|C1|plataforma|Guardará el mensaje original antes de derivar indicadores.|Imprescindible|Prueba en laboratorio|persistencia|
|REQ-0005|C1|plataforma|Aceptará dos transmisiones idénticas con un solo resultado.|Imprescindible|Prueba en laboratorio|reintento|
|REQ-0006|C1|plataforma|Rechazará dos contenidos diferentes con la misma fecha.|Imprescindible|Prueba en laboratorio|conflicto|
|REQ-0007|C1|calidad|Calculará cobertura para cada uno de los cinco canales.|Imprescindible|Prueba en laboratorio|cadencias|
|REQ-0008|C1|calidad|Excluirá valores fuera de rango o con indicador Q malo.|Imprescindible|Prueba en laboratorio|calidad|
|REQ-0009|C1|calidad|Suspenderá el diagnóstico si alguna cobertura es inferior a 0,95.|Imprescindible|Prueba en laboratorio|corte|
|REQ-0010|C1|servicio|Advertirá cuando falten dos periodos de publicación de la pasarela.|Imprescindible|Prueba en laboratorio|reloj|
|REQ-0011|C2|diagnóstico|Publicará riesgo entre cero y uno por ventana utilizable.|Imprescindible|Prueba en laboratorio|riesgo|
|REQ-0012|C2|diagnóstico|Asignará una prioridad y un plazo a cada riesgo válido.|Imprescindible|Prueba en laboratorio|plazos|
|REQ-0013|C2|maqueta|Vinculará cada canal a un nodo identificable del activo.|Imprescindible|Prueba en laboratorio|maqueta|
|REQ-0014|C3|órdenes|Exigirá credencial de operador para abrir o cerrar una orden.|Imprescindible|Prueba en laboratorio|roles|
|REQ-0015|C3|órdenes|Conservará un único expediente por ventana.|Imprescindible|Prueba en laboratorio|orden|
|REQ-0016|C3|órdenes|Exigirá hallazgo para cerrar y conservará su fecha de cierre.|Imprescindible|Prueba en laboratorio|cierre|
|REQ-0017|C4|escenarios|Multiplicará solo la vibración por 1,15 en el primer escenario.|Deseable|Prueba en laboratorio|escenarios|
|REQ-0018|C4|escenarios|Multiplicará solo los ciclos por 1,30 en el segundo escenario.|Deseable|Prueba en laboratorio|escenarios|
|REQ-0019|C5|puerta|Separará cronológicamente calibración y prueba sin bloques compartidos.|Imprescindible|Prueba en laboratorio|puerta|
|REQ-0020|C5|puerta|Publicará MAE y RMSE en dB y el error de persistencia.|Imprescindible|Prueba en laboratorio|puerta|
|REQ-0021|C6|archivo|Restaurará desde copia consistente las ventanas y órdenes.|Imprescindible|Prueba en laboratorio|copia|
|REQ-0022|C6|despliegue|Levantará activo y plataforma en dos contenedores.|Imprescindible|Demostración en Linux|compose|
|REQ-0023|C2|explotación|Medirá reducción trimestral del 20 % y falsas alarmas inferiores al 10 %.|Imprescindible|Análisis en operación|campo|
|REQ-0024|C5|instrumentación|Contrastará las medidas del edificio con referencia de tolerancia ±5 %.|Imprescindible|Análisis en operación|campo|
