# Contraste con ascensores en servicio
## Dos trimestres del metro de Nueva York
La instantánea contiene 2.347 registros mensuales de 392 ascensores entre enero y junio de 2025. Se seleccionaron todos los registros de tipo Elevator de esos meses. Para comparar la misma población se excluyeron dos equipos con meses ausentes y 46 que, aun con seis registros, tuvieron al menos un mes con cero horas contabilizadas. La cohorte resultante contiene 344 ascensores.

|Indicador de la cohorte|Enero–marzo|Abril–junio|
|---|---:|---:|
|Paradas no programadas|1.791|1.432|
|Paradas programadas|1.575|1.561|
|Horas contabilizadas|741.135,217|750.998,317|
|Paradas no programadas por 1.000 h|2,4166|1,9068|
|Disponibilidad ponderada por horas|97,293 %|97,635 %|

La tasa divide la suma de las paradas por la suma de las horas contabilizadas. La disponibilidad divide las horas disponibles entre las contabilizadas. Como caso individual reproducible se tomó el primer código en orden alfabético de la cohorte: EL103, estación 191ST-BWY7-1. Este equipo pasó de 10 a 13 paradas no programadas, mientras que su disponibilidad pasó del 90,917 % al 93,585 %. Frecuencia de incidencias y duración fuera de servicio describen aspectos distintos del mismo activo.

El denominador publicado por la MTA son horas. Para evaluar el objetivo REQ-0023 de ASC-01 hacen falta ciclos, alertas revisadas y una fecha de intervención del piloto. La comparación anterior sirve como referencia observacional externa. [Catálogo y diccionario de la MTA](https://data.ny.gov/d/rc78-7x78).

**Reproducción.** Ejecutar `python evidencia/comparacion_publica/comparar.py` desde la raíz. El [CSV original de la consulta](mta_2025_S1.csv) conserva los nombres de las columnas. La consulta usó el recurso rc78-7x78, seleccionó month, equipment_code, station_name, unscheduled_outages, scheduled_outages, _24_hour_hours_available y _24_hour_total_hours, ordenó por equipment_code y month y aplicó un límite de 50.000 filas. Intervalo semiabierto desde 2025-01-01 hasta 2025-07-01. [API de origen](https://data.ny.gov/resource/rc78-7x78.csv).

## Contraste físico de desplazamiento vertical
Una investigación de Columbia comparó la distancia estimada al viajar una planta en ascensor con una altura de referencia medida con cinta. En cada edificio realizó diez viajes, cinco ascendentes y cinco descendentes. La [transcripción de la tabla 3](alturas_columbia.csv) conserva las magnitudes redondeadas y las razones porcentuales que publicaron los autores.

|Edificio|Referencia de una planta|Error medio publicado|Error sobre altura publicado|
|---|---:|---:|---:|
|CEPSR|4,65 m|0,08 m|1,6 %|
|Mudd|3,67 m|0,06 m|1,7 %|
|Pupin|3,48 m|0,09 m|2,7 %|

Las tres razones medias son inferiores al 5 %. La tabla no desglosa los errores de cada viaje ni aporta observaciones UTC. Acredita que el procedimiento se ha aplicado a ascensores físicos. Certificar el sensor virtual o el del edificio ASC-01 exigiría comparar ese instrumento con una referencia propia. [Artículo original, tabla 3 y sección 5.1](https://www.cs.columbia.edu/~hgs/papers/Song12_Finding.pdf#page=9).

## Contraste de usuarios
Burova y colaboradores probaron una interfaz de asistencia con expertos del sector de mantenimiento de ascensores. Su trabajo aporta un antecedente metodológico para observar tareas y recoger comentarios. La revisión de ASC-01 requiere que alguien ajeno al desarrollo pruebe este panel y registre sus observaciones. [Artículo de los autores, CHI 2020](https://doi.org/10.1145/3313831.3376405).
