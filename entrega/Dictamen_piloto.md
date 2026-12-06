# Dictamen sobre el uso de ASC-01 en mantenimiento

**Decisión:** se puede utilizar el prototipo para practicar la planificación de una visita y auditar la decisión. Queda abierta la aceptación para movilizar personal en un edificio a partir del aviso del gemelo.

## Contraste documental del concepto de operación

**Método y procedencia.** Revisión de escritorio realizada por el asistente sobre la interfaz y las pruebas del proyecto. Se tomó el papel funcional del responsable de turno. No intervino una persona usuaria externa.

|Situación de turno|Qué información tiene quien decide|Conclusión de la revisión|
|---|---|---|
|Aparece una ventana urgente|El panel identifica la tracción, muestra el riesgo simulado a 24 h y expresa el plazo de revisión en UTC del simulador.|Se puede localizar el equipo y abrir una orden motivada. Conviene explicar junto a la urgencia cuántas alertas de este tipo resultaron falsas en la prueba reservada: 17 de 27.|
|La pasarela deja de comunicar tras una ventana válida|El indicador de enlace y el diagnóstico de la ventana seleccionada se muestran por separado.|El último diagnóstico válido conserva su utilidad histórica. Como mejora, señalar junto a la recomendación su antigüedad cuando el enlace se pierde.|
|La ventana recibida tiene calidad insuficiente|El servicio suspende el cálculo y pide comprobar el enlace y la instrumentación.|El operador dispone de un siguiente paso sin atribuir el problema al motor.|

Estas conclusiones proceden de la [interfaz implementada](../panel.html) y del [ensayo independiente de tracción](../evidencia/comparacion_traccion/README.md). La facilidad de uso por otra persona queda pendiente de observación.

## Dictamen de aceptación por requisito

|Requisito|Resultado comprobado|Dictamen|
|---|---|---|
|REQ-0023. Reducción de averías de al menos el 20 % y menos del 10 % de falsas alertas|En el piloto simulado, 6 averías en 55.577 ciclos frente a 3 en 57.122. Reducción del 51,4 %. Se descartaron 5 de 7 alertas (71,4 %).|El ensayo virtual incumple el objetivo conjunto. La eficacia en explotación queda sin acreditar.|
|REQ-0024. Desviación instrumental dentro del ±5 %|En cinco canales virtuales, 30 de 2.340 lecturas superaron el límite. Las 30 correspondían a la deriva inyectada en corriente.|Se verificó la detección de la deriva. La precisión de los instrumentos instalados queda sin acreditar.|

La [campaña reproducible](../evidencia/campana_simulada/README.md) permite recalcular los resultados. Como contraste físico externo, 344 ascensores de la MTA pasaron de 2,4166 a 1,9068 paradas por 1.000 horas en dos trimestres de 2025. El conjunto carece de ciclos y de decisiones de ASC-01. En tres edificios de Columbia se publicaron errores medios de desplazamiento de entre el 1,6 % y el 2,7 % con instrumentos de aquel estudio. Ambos contrastes y sus fuentes se pueden consultar en el [informe de datos públicos](../evidencia/comparacion_publica/README.md).
