# Comparación independiente del diagnóstico de tracción

Se evalúa la decisión de emitir una alerta urgente al final de una ventana de 15 minutos. Cada día simulado produce un pronóstico para las siguientes 24 horas. Los modelos observan las mismas ventanas en modo pasivo. El desgaste se reinicia al ocurrir una avería. Ningún aviso modifica el historial que se utiliza para evaluar al otro modelo.

El programa usa el simulador de telemetría y la función de diagnóstico del servicio. En el primer año sintético (365 días, semilla 781) se eligen dos umbrales por máxima puntuación F1, uno sobre el riesgo y otro sobre el percentil 95 de vibración. Se exploran 0,01 a 0,99 en pasos de 0,01 y 1 a 10 mm/s en pasos de 0,1. En caso de empate se prefieren menos falsos positivos y luego el umbral mayor. El segundo año (366 días, semilla 782) se genera después de fijar ambas reglas. Se conserva el umbral operativo del panel como tercera referencia.

|Regla en el año reservado|Fallos detectados / 29|Avisos falsos / emitidos|Preaviso mediano entre aciertos|
|---|---:|---:|---:|
|Panel, riesgo ≥ 0,75|10 / 29|17 / 27|19,98 h|
|Riesgo ajustado ≥ 0,60|16 / 29|29 / 45|15,67 h|
|Vibración ≥ 4,8 mm/s|6 / 29|13 / 19|16,38 h|

El ajuste detecta seis fallos adicionales a cambio de doce falsas alertas más que el panel. Las tres reglas superan el límite del 10 % de falsas alertas. Se conserva la configuración del panel y se propone contrastar el coste de las visitas con el de las omisiones antes de cambiarla. El ensayo mide generalización a otra trayectoria del mismo simulador. El instante de fallo se sortea uniformemente dentro de las 24 horas con un generador independiente. El preaviso describe ese supuesto temporal y requiere mediciones de campo para interpretarse en un ascensor.

Desde la raíz, ejecutar `python herramientas/comparar_diagnosticos.py`. Los CSV contienen el instante de decisión y de fallo en segundos UTC virtuales, el riesgo y la vibración. Una casilla de fallo vacía indica 24 horas sin evento. [Resultados completos](resultados.json) · [Ajuste](ajuste.csv) · [Prueba reservada](prueba.csv).
