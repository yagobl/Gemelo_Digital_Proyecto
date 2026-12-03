# Fichas y evaluación de modelos
## MOD-001 v1.0 · Cinemática del recorrido
Nivel 1, modelo físico simplificado. Su propósito es producir una referencia de posición para el servicio de supervisión. Entradas: instante lógico en segundos, separación extrema L = 15 m, duración de viaje T = 20 s, periodo de salida 60 s. Durante ascenso la posición es L·(1 − cos(πu))/2 con u limitado a [0,1] y u = tiempo desde inicio de viaje / T. En descenso se refleja la trayectoria alrededor del punto medio.
La salida cabina.posicion se publica cada 5 s. Al alcanzar la parada el modelo conserva la cota durante 40 s. El perfil tiene velocidad inicial y final cero, velocidad máxima Lπ/(2T) ≈ 1,18 m/s y aceleración máxima Lπ²/(2T²) ≈ 0,185 m/s². Las guías y el motor de la maqueta permanecen fijos. El ascensor atraviesa plantas intermedias sin modelar llamadas de vecinos.
Calibración de diseño: se fijan L y T según las dimensiones de laboratorio. Los puntos analíticos de ascenso son 0, 7,5 y 15 m a 0, 10 y 20 s respectivamente. La prueba recorrido comprueba extremos. El rango verificado en simulación es [0,15] m. Para calibrar en campo, ajustar L con cotas de referencia y T con viajes sin parada intermedia. Revalidar después de sustituir encoder o cambiar perfil del variador. La tolerancia del borrador se comprobará con medidas simultáneas.
## MOD-002 v1.0 · Riesgo de tracción
Nivel 2, diagnóstico mediante clasificador bayesiano gaussiano. La pregunta es qué prioridad de revisión asignar al perfil observado. El generador define dos clases sintéticas (sin fallo y con fallo en el horizonte supuesto de 24 h). La etiqueta se asigna al generar el perfil. Ese horizonte es una convención del experimento; las etiquetas no proceden del seguimiento longitudinal de averías.
Cada ventana válida aporta P95 de vibración, media de temperatura, P95 de corriente y diferencia del contador. Para cada clase se ajustan frecuencia previa, media y varianza de cada rasgo. La puntuación suma el logaritmo de la probabilidad previa y las logverosimilitudes gaussianas. La normalización de las dos puntuaciones produce una probabilidad en [0,1]. La hipótesis de independencia condicional simplifica la inferencia, pero una misma carga puede elevar corriente y temperatura.
|Parámetro de generación|Clase sin fallo|Clase con fallo|Desviación|
|---|---|---|---|
|Vibración, mm/s|2,5|4,8|1,1|
|Temperatura, °C|43|56|8|
|Corriente, A|11|12|2,4|
|Ciclos por ventana|14|18|5|
Tabla 8. Centros nominales y dispersión del generador. Se truncan valores negativos. La prevalencia de diseño es 18 %. Se entrenan 6.000 perfiles con semilla 723 y se reservan 2.000 de la semilla 724. Repetir con python diagnostico.py. Este ensayo comprueba la inferencia en el dominio sintético.
Criterio fijado: Brier inferior al predictor de prevalencia. Resultado 0,0440 frente a 0,1511. Con umbral urgente 0,75 se obtienen 237 verdaderos positivos, 17 falsos positivos, 134 falsos negativos y 1.612 verdaderos negativos. El umbral detecta 237 de 371 perfiles positivos. La fracción de alertas urgentes descartadas en este ensayo es 17/254 = 6,69 %. No extrapolarla al trimestre del edificio.
El servicio propone 4 h para p ≥ 0,75, 24 h para 0,35 ≤ p < 0,75 y 168 h para el resto. Son plazos de planificación de laboratorio. Los escenarios aplican un cambio aislado al perfil. Representar un 30 % más de ciclos por ventana supone que el tráfico se reparte igual durante el día. El modelo no identifica causalidad ni simula el calentamiento acumulado. Se revalidará mensualmente con partes e incidencias cerradas, y tras una reparación importante.
## MOD-003 v1.0 · Vibración de puerta a un minuto
Nivel 3, comportamiento temporal de un componente. Entrada: mediana en dB del último minuto completo. Salida: predicción en dB para el minuto siguiente en /api/puerta. Ejecución histórica sobre datos publicados. Los otros dos canales se conservan para trazabilidad. El modelo AR(1) se ajusta por mínimos cuadrados exclusivamente en los primeros 326 minutos.
La ecuación ajustada es vibración siguiente = 3,565555 + 0,903934 × vibración actual. Hay 325 parejas de entrenamiento y 139 parejas en los últimos 140 minutos. La pareja que cruza el corte se excluye. El conjunto de prueba es posterior e independiente del ajuste dentro de la misma campaña. Por tanto no acredita generalización a otros edificios. Dominio de entrada de calibración de 6,12 a 98,46 dB. En el tramo final aparecen lecturas hasta 3,12 dB, fuera de ese dominio.
|Medida en el tramo reservado|Resultado|Interpretación|
|---|---|---|
|MAE del AR(1)|1,8631 dB|Desviación absoluta media por predicción|
|RMSE del AR(1)|5,6639 dB|Mayor sensibilidad a saltos|
|Sesgo medio|+0,7232 dB|Tendencia a sobreestimar|
|Máximo absoluto|59,3440 dB|Un cambio brusco compromete el pronóstico|
|MAE de persistencia|1,3171 dB|Última observación como predicción|
Tabla 9. Validación con campaña real de Axenie y Bortoli. Fuente: evidencia/validacion_puerta.json. La persistencia reduce el MAE unos 0,55 dB. El panel conserva el candidato AR para inspección, y el informe recomienda persistencia como referencia operativa hasta ensayar otra campaña. Los residuos grandes y la deriva del rango motivan separar viajes y reposo si se dispone de eventos de puerta. Esta validación no certifica el diagnóstico de tracción.
## Experimento contrafactual reproducible
Con inicio UTC 900 y modo normal, el perfil base contiene 2,496 mm/s, 41,967 °C, 12,284 A y 14 ciclos. Base: 0,47 % de riesgo. Con 2,8704 mm/s aumenta a 0,91 %. Con 18,2 ciclos aumenta a 0,96 %. Los tres conservan prioridad de rutina. El valor fraccionario expresa carga media equivalente del escenario. Con desgaste inyectado en ese inicio el perfil alcanza 6,988 mm/s y 59,967 °C y el riesgo base sube a 99,88 %. Una desconexión produce cero escenarios.
## Relación con el marco de la propuesta
St es el estado de marcha, posición y condición del activo. Ot contiene lecturas y calidad. Dt agrupa cobertura, rasgos, posición, estimación y versión de modelo. Qt reúne riesgo, prioridad y plazo. Ut es la apertura o cierre humano de la orden. Rt se observa a escala trimestral mediante exposición, averías y falsas alarmas. Un lote permite reconstruir Ot y Dt; contrastar Rt exige partes físicos y ciclos reales.
