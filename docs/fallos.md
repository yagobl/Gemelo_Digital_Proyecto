# Diagnóstico y límites de atribución
|Modo bajo estudio|Observación y comprobación|Decisión del servicio|Evidencia de validación|
|---|---|---|---|
|Degradación de tracción inyectada|Suben vibración y temperatura. La ventana mantiene cobertura por canal.|Prioriza una revisión del motor y conserva la serie de la maqueta en la orden.|Modo desgaste, ensayo de plazos y programación.|
|Pérdida de comunicación de un captador|Q=1 con valor residente. El valor puede parecer normal.|Cuenta fallos Q y suspende la inferencia cuando cae la cobertura.|Ensayo calidad, dos defectos en 900 muestras.|
|Fallo de instrumento|El captador declara K=10 incluso con valor dentro de límites.|Excluye la lectura y registra fallo de sensor.|Ensayo codigo_sensor con corriente nominal.|
|Saturación o escala incorrecta|K=20 o K=30 o violación de límites al llegar al borde.|Excluye dato, preserva captura y permite inspeccionar el original.|Ensayo calidad con vibración superior al rango.|
|Reinicio del contador|Dos lecturas de ciclos válidas se suceden en orden decreciente.|Inhibe los tres escenarios y comunica contador reiniciado.|Ensayo reinicio_contador.|
|Transición brusca de la puerta|Residuo de +59,344 dB en el minuto relativo 333.|Contrastar el evento en el histórico de puerta antes de atribuir una avería.|Campaña independiente, cinco mayores residuos en ensayos.json.|
Tabla 19. Relación entre observación, diagnóstico y decisión. Fuente: implementación y campaña de Axenie y Bortoli. La tracción simulada agrupa el comportamiento del motor y la transmisión. Discriminar holgura de polea, desalineación y fallo de rodamiento exigiría canales adicionales, un régimen de carga conocido y partes inspeccionados.
