# Fichas de señales según el anexo 10.2
## motor.vibracion
Elemento: ASC-01 / motor. Origen: activo.py, registro JSON muestras[t][1][motor.vibracion]. Sentido: lectura. Periodo: 1 s, con marca UTC igual a inicio + t.
Tipo: real. Unidad: mm/s RMS. Rango inclusivo de 0 a 25. Código fuera de rango inferior K=20 y superior K=30. Un fallo de comunicación Q=1 o de sensor K=10 excluye la lectura. Q=0 y K=0 habilitan el control de coherencia en el borde.
MOD-002 usa el P95 y lo modifica en el escenario de vibración.
## motor.corriente
Elemento: ASC-01 / motor. Origen: activo.py, registro JSON muestras[t][1][motor.corriente]. Sentido: lectura. Periodo: 1 s, con marca UTC igual a inicio + t.
Tipo: real. Unidad: A. Rango inclusivo de 0 a 45. Código fuera de rango inferior K=20 y superior K=30. Un fallo de comunicación Q=1 o de sensor K=10 excluye la lectura. Q=0 y K=0 habilitan el control de coherencia en el borde.
MOD-002 utiliza el P95 para caracterizar el esfuerzo eléctrico.
## motor.temperatura
Elemento: ASC-01 / motor. Origen: activo.py, registro JSON muestras[t][1][motor.temperatura]. Sentido: lectura. Periodo: 5 s, con marca UTC igual a inicio + t.
Tipo: real. Unidad: °C. Rango inclusivo de -10 a 110. Código fuera de rango inferior K=20 y superior K=30. Un fallo de comunicación Q=1 o de sensor K=10 excluye la lectura. Q=0 y K=0 habilitan el control de coherencia en el borde.
MOD-002 utiliza la media de la ventana para representar carga térmica.
## cabina.posicion
Elemento: ASC-01 / cabina. Origen: activo.py, registro JSON muestras[t][1][cabina.posicion]. Sentido: lectura. Periodo: 5 s, con marca UTC igual a inicio + t.
Tipo: real. Unidad: m. Rango inclusivo de 0 a 15. Código fuera de rango inferior K=20 y superior K=30. Un fallo de comunicación Q=1 o de sensor K=10 excluye la lectura. Q=0 y K=0 habilitan el control de coherencia en el borde.
MOD-001 proporciona la posición que se proyecta en la cabina del panel.
## puerta.ciclos
Elemento: ASC-01 / puerta. Origen: activo.py, registro JSON muestras[t][1][puerta.ciclos]. Sentido: lectura. Periodo: 5 s, con marca UTC igual a inicio + t.
Tipo: entero. Unidad: ciclos. Rango inclusivo de 0 a 10000000. Código fuera de rango inferior K=20 y superior K=30. Un fallo de comunicación Q=1 o de sensor K=10 excluye la lectura. Q=0 y K=0 habilitan el control de coherencia en el borde.
MOD-002 usa la diferencia entre el último y el primer valor válido para caracterizar tráfico.
