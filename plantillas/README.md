# Recogida de evidencia del edificio ASC-01
Las plantillas vacías cubren los dos requisitos de campo y el contraste externo del CONOPS. Conservar los originales cumplimentados en el archivo autorizado del mantenedor y anotar la revisión de software, el responsable, la zona horaria del edificio y la fecha de extracción.

## REQ-0024 · Medidas pareadas
Copiar medidas.csv dos veces, para el instrumento instalado y para una referencia independiente. Registrar sus números de serie, calibración e incertidumbre, condición de carga y posición inicial de la cabina. Fijar antes del ensayo el comienzo y fin exclusivo del intervalo en segundos Unix UTC. La muestra lenta corresponde a segundos múltiplos de cinco y la rápida a segundos enteros. Anotar los cinco tags con las unidades del catálogo.
```sh
python campo.py medidas instrumento.csv referencia.csv --inicio 1800 --fin 2700
```
Sustituir los tiempos del ejemplo por los de la campaña real. Por canal se obtienen parejas válidas, medidas sin pareja, muestras ausentes en ambos ficheros, errores superiores al 5 % y máximo error absoluto. Si una referencia vale cero, el criterio exige igualdad. El código de salida 0 indica conformidad de la ventana, 1 señala cobertura incompleta o desviación y 2 indica entrada inválida. El modo sin intervalo conserva la comparación histórica entre observaciones presentes y carece de información para detectar huecos compartidos.

## REQ-0023 · Seguimiento trimestral
En jornadas.csv registrar una fila por fecha local con los ciclos que realmente completó el ascensor. Usar cero únicamente si consta que no hubo ciclos. En partes.csv registrar un ID estable por incidente o alerta, con su fecha de origen. Consolidar las reaperturas del mismo incidente y conservar una fila por alerta con su estado a la fecha de corte. Los tipos admitidos son averia_imprevista, alerta_confirmada, alerta_descartada y alerta_pendiente. Una avería y una alerta asociada son observaciones diferentes y deben tener identificadores distintos.
```sh
python campo.py partes jornadas.csv partes.csv 2026-01-01 2026-04-01
```
Las dos fechas identifican los comienzos de trimestres naturales completos del mismo activo. Pueden ser no consecutivos si su exposición es comparable. Documentar la razón de la elección, ocupación, intervenciones mayores y criterio del mantenedor para confirmar una alerta. El programa comprueba que no falten días ni se repitan partes. Devuelve los recuentos, la reducción de averías por ciclo y la fracción de falsas alarmas sobre las revisadas. Publicar junto a esa fracción el número de alertas pendientes. Un denominador nulo deja el indicador indeterminado.

## A1 · Revisión independiente del CONOPS
Usar [el acta de contraste](contraste_CONOPS.md) en una sesión con un mantenedor o usuario externo. Conservar observaciones, cambios acordados y evidencia de repetición. Hasta recibir esa evidencia, el contraste externo sigue abierto.
