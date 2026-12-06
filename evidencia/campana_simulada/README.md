# Campaña virtual de ASC-01

Se generaron 181 jornadas entre enero y junio de 2025 y se aplicó el diagnóstico de tracción a una ventana diaria de 900 segundos. La simulación permite auditar el recorrido desde una señal hasta una alerta, un parte y un indicador trimestral. Todos los registros de esta carpeta son sintéticos.

| Indicador | Resultado | Interpretación |
|---|---:|---|
| Averías imprevistas por 10.000 ciclos | 1,08 en el primer trimestre y 0,53 en el segundo | Reducción simulada del 51,4 %. Los recuentos son pequeños, 6 y 3 averías. |
| Alertas urgentes descartadas en el segundo trimestre | 5 de 7 (71,4 %) | Supera el máximo admisible del 10 %. |
| Fallos potenciales anticipados en ambos trimestres | 5 de 11 | Se escaparon 6. Hubo además 19 avisos urgentes sin fallo potencial entre 170 jornadas negativas. |
| Instrumentos virtuales dentro del ±5 % | 2.310 de 2.340 pares | El comparador localizó las 30 lecturas de corriente con deriva. Los cinco canales tienen cobertura completa. |

## Cómo se construyeron las etiquetas

La exposición diaria depende del día de la semana. El desgaste acumulado sube con los ciclos y modifica la vibración, la temperatura y la corriente. La carga y la temperatura ambiente varían entre jornadas. El programa pasa las lecturas por las funciones de validación y diagnóstico empleadas en servicio y registra las cuatro entradas y el riesgo en [pronosticos.csv](pronosticos.csv).

La ley de avería sortea un fallo potencial dentro de las 24 horas con probabilidad `min(0.95, 0.005 + 0.35 × desgaste³)`. El riesgo del clasificador se calcula con las señales, sin acceso al sorteo. Durante el primer trimestre las alertas se observan en silencio. En el segundo, cada alerta urgente desencadena una intervención cuya probabilidad supuesta de éxito es del 85 %. Una reparación eficaz puede evitar un fallo potencial y reinicia el desgaste. Una avería observada también reinicia el desgaste. La etiqueta de alerta confirmada indica que se había sorteado un fallo potencial. Solo el simulador tiene acceso a ese dato.

La comparación trimestral mezcla el efecto de estas hipótesis y el azar de una sola trayectoria. La proporción de falsas alertas del piloto usa las siete intervenciones como denominador. La matriz de pronósticos usa las 181 ventanas y el fallo potencial previo a la intervención como etiqueta.

Para el contraste instrumental se toma una ventana de 15 minutos. La señal virtual ideal actúa como referencia. El segundo instrumento incorpora sesgo del 1 % y ruido uniforme de ±2 %, salvo el contador, que se copia exactamente. Entre los segundos 420 y 449 se inyecta una deriva adicional del 8 % en corriente. Estos parámetros prueban la detección de errores mediante una referencia conocida. La exactitud física del sensor sigue pendiente de calibración.

## Reproducción desde la raíz del proyecto

```sh
python herramientas/simular_campana.py
python campo.py partes evidencia/campana_simulada/jornadas.csv evidencia/campana_simulada/partes.csv 2025-01-01 2025-04-01
python campo.py medidas evidencia/campana_simulada/sensor.csv evidencia/campana_simulada/referencia.csv --inicio 1735689600 --fin 1735690500
```

El último comando debe terminar con código 1 por la deriva inyectada. El [informe de resultados](resultados.json) contiene las cuentas por canal y la matriz completa. La evidencia de ascensores reales dispone de su [propio informe de procedencia](../comparacion_publica/README.md).
