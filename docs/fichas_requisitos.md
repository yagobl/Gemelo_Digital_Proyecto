# Fichas individuales de requisitos

El estado corresponde al ámbito indicado en cada ficha. La matriz cita el resultado observado. Los casos de campo tienen un procedimiento preparado y requieren la aceptación del mantenedor.

## REQ-0001

**Obligación.** Emitirá 900 muestras rápidas y 180 lentas por cuarto de hora.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: activo ([activo.py](../activo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [cadencias](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: 900/180 muestras por tag según periodo.

## REQ-0002

**Obligación.** Mantendrá la posición en el intervalo cerrado de 0 a 15 m.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: activo ([activo.py](../activo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [recorrido](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Extremos observados de 0 y 15 m.

## REQ-0003

**Obligación.** Fechará cada lote en UTC sobre una frontera de 900 s.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: pasarela ([pasarela.py](../pasarela.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [contrato](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Cuatro cargas inválidas rechazadas.

## REQ-0004

**Obligación.** Guardará el mensaje original antes de derivar indicadores.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: plataforma ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [persistencia](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: El crudo coincide y reconstruye el informe.

## REQ-0005

**Obligación.** Aceptará dos transmisiones idénticas con un solo resultado.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: plataforma ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [reintento](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Una ventana tras dos envíos.

## REQ-0006

**Obligación.** Rechazará dos contenidos diferentes con la misma fecha.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: plataforma ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [conflicto](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Captura contradictoria rechazada.

## REQ-0007

**Obligación.** Calculará cobertura para cada uno de los cinco canales.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: calidad ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [cadencias](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Cinco coberturas iguales a uno en modo normal.

## REQ-0008

**Obligación.** Excluirá valores fuera de rango o con indicador Q malo.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: calidad ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [calidad](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: 898/900 lecturas válidas tras dos defectos.

## REQ-0009

**Obligación.** Suspenderá el diagnóstico si alguna cobertura es inferior a 0,95.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: calidad ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [corte](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Corte total y parcial inhiben escenarios.

## REQ-0010

**Obligación.** Advertirá cuando falten dos periodos de publicación de la pasarela.

- Origen y prioridad: C1 del [CONOPS](conops.md), imprescindible.
- Componente asignado: servicio ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [reloj](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: A 15 s activo, a 16 s sin enlace.

## REQ-0011

**Obligación.** Publicará riesgo entre cero y uno por ventana utilizable.

- Origen y prioridad: C2 del [CONOPS](conops.md), imprescindible.
- Componente asignado: diagnóstico ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [riesgo](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Brier 0,0440 y salidas acotadas.

## REQ-0012

**Obligación.** Asignará una prioridad y un plazo a cada riesgo válido.

- Origen y prioridad: C2 del [CONOPS](conops.md), imprescindible.
- Componente asignado: diagnóstico ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [plazos](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: 168 h en normal y 4 h en desgaste.

## REQ-0013

**Obligación.** Vinculará cada canal a un nodo identificable del activo.

- Origen y prioridad: C2 del [CONOPS](conops.md), imprescindible.
- Componente asignado: maqueta ([maqueta.gltf](../maqueta.gltf)).
- Método y lugar: Prueba, laboratorio.
- Caso: [maqueta](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Cinco vínculos únicos coinciden con el glTF.

## REQ-0014

**Obligación.** Exigirá credencial de operador para abrir o cerrar una orden.

- Origen y prioridad: C3 del [CONOPS](conops.md), imprescindible.
- Componente asignado: órdenes ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [roles](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: HTTP 403 al abrir orden con rol pasarela.

## REQ-0015

**Obligación.** Conservará un único expediente por ventana.

- Origen y prioridad: C3 del [CONOPS](conops.md), imprescindible.
- Componente asignado: órdenes ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [orden](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Una única apertura, corte rechazado.

## REQ-0016

**Obligación.** Exigirá hallazgo para cerrar y conservará su fecha de cierre.

- Origen y prioridad: C3 del [CONOPS](conops.md), imprescindible.
- Componente asignado: órdenes ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [cierre](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Cierre con fecha. Repetición rechazada.

## REQ-0017

**Obligación.** Multiplicará solo la vibración por 1,15 en el primer escenario.

- Origen y prioridad: C4 del [CONOPS](conops.md), deseable.
- Componente asignado: escenarios ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [escenarios](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Factor 1,15 sin variar los otros tres rasgos.

## REQ-0018

**Obligación.** Multiplicará solo los ciclos por 1,30 en el segundo escenario.

- Origen y prioridad: C4 del [CONOPS](conops.md), deseable.
- Componente asignado: escenarios ([diagnostico.py](../diagnostico.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [escenarios](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Factor 1,30 sin variar los otros tres rasgos.

## REQ-0019

**Obligación.** Separará cronológicamente calibración y prueba sin bloques compartidos.

- Origen y prioridad: C5 del [CONOPS](conops.md), imprescindible.
- Componente asignado: puerta ([puerta.py](../puerta.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [puerta](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: 325 pares de ajuste y 139 de prueba.

## REQ-0020

**Obligación.** Publicará MAE y RMSE en dB y el error de persistencia.

- Origen y prioridad: C5 del [CONOPS](conops.md), imprescindible.
- Componente asignado: puerta ([puerta.py](../puerta.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [puerta](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: MAE 1,8631 dB y RMSE 5,6639 dB.

## REQ-0021

**Obligación.** Restaurará desde copia consistente las ventanas y órdenes.

- Origen y prioridad: C6 del [CONOPS](conops.md), imprescindible.
- Componente asignado: archivo ([archivo.py](../archivo.py)).
- Método y lugar: Prueba, laboratorio.
- Caso: [copia](../test_sistema.py).
- Estado: Verificado en laboratorio.
- Resultado: Copia restaurada da el mismo estado.

## REQ-0022

**Obligación.** Levantará activo y plataforma en dos contenedores.

- Origen y prioridad: C6 del [CONOPS](conops.md), imprescindible.
- Componente asignado: despliegue ([compose.yaml](../compose.yaml)).
- Método y lugar: Demostración, Linux.
- Caso: [compose](../comprobar_despliegue.py).
- Estado: Verificado en Linux.
- Resultado: Linux reconstruye los dos procesos y recupera tras corte.

## REQ-0023

**Obligación.** Medirá reducción trimestral del 20 % y falsas alarmas inferiores al 10 %.

- Origen y prioridad: C2 del [CONOPS](conops.md), imprescindible.
- Componente asignado: explotación ([campo.py](../campo.py)).
- Método y lugar: Análisis, operación.
- Caso: [campo](../campo.py).
- Estado: Propuesto para aceptación en campo.
- Resultado: Simulación: reducción 51,4 %, falsas 5/7. Campo pendiente.

## REQ-0024

**Obligación.** Contrastará las medidas del edificio con referencia de tolerancia ±5 %.

- Origen y prioridad: C5 del [CONOPS](conops.md), imprescindible.
- Componente asignado: instrumentación ([campo.py](../campo.py)).
- Método y lugar: Análisis, operación.
- Caso: [campo](../campo.py).
- Estado: Propuesto para aceptación en campo.
- Resultado: Patrón virtual: 30/2340 pares fuera del 5 %. Campo pendiente.
