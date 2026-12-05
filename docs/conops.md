# ASC-01 · Concepto de operación
## 1. Propósito y decisión
Cada cuarto de hora el responsable de mantenimiento decide si reserva una visita al edificio. Hoy un parte de avería llega después de la parada. Para anticiparse necesita tres cosas juntas: una señal que pueda rastrear, una explicación de qué componente inspeccionar y una constancia de su decisión. El activo representado es un único ascensor residencial eléctrico de seis paradas. Altura entre plantas de 3 m, recorrido de 15 m. Estas dimensiones son supuestos de ingeniería del simulador.

## 2. Contexto y fronteras
La instalación de referencia reúne cabina, motor de tracción, puerta y pasarela. El proyecto dispone del borrador S01, sin planos certificados, series de averías ni acceso al controlador del edificio. El simulador produce los canales de tracción. Una campaña pública de una puerta de otro ascensor alimenta una segunda línea de validación. Sus unidades, horarios y procedencia se conservan por separado. El técnico sigue siendo responsable de inspeccionar la instalación según los procedimientos del mantenedor.

## 3. Vista operacional OV-1
```mermaid
flowchart LR
 A[Ascensor simulado] --> G[Pasarela]
 G --> R[Registro crudo]
 R --> Q[Control de calidad]
 Q --> D[Diagnóstico y escenarios]
 D --> M[Responsable de mantenimiento]
 M --> O[Orden de revisión]
 O --> T[Técnico de campo]
 T --> H[Hallazgo y cierre]
 P[Campaña pública de puerta] --> V[Calibración y validación]
 V --> M
```
Figura 1. Intercambios de información y responsabilidad. Elaboración para ASC-01.

## 4. Actores y capacidades
|Código|Actor y prioridad|Decisión y valor observable|
|---|---|---|
|C1|Operación · imprescindible|Distinguir un activo en marcha de una pérdida de telemetría mediante antigüedad y cobertura.|
|C2|Planificación · imprescindible|Asignar una visita a partir de riesgo relativo, componente y plazo.|
|C3|Mantenedor · imprescindible|Registrar una intervención y recuperar su resultado al cambiar de turno.|
|C4|Ingeniería · deseable|Comparar un incremento de vibración y otro de tráfico antes de modificar el calendario.|
|C5|Modelización · imprescindible|Cuantificar el error en una campaña independiente del simulador.|
|C6|Administración · imprescindible|Reiniciar el servicio y recuperar el histórico después de una incidencia.|
Tabla 1. Capacidades derivadas del borrador individual.

## 5. Turno de operación
Al comienzo del turno el operador comprueba el identificador de activo y la última ventana. Si faltan lecturas, abre incidencia de instrumentación y espera a recuperar una ventana suficiente. Si hay observaciones fiables, compara el estado base con los escenarios. Una alarma por vibración orienta la revisión hacia tracción. El operador abre la orden, el técnico contrasta el hallazgo en campo y registra su conclusión. Una orden abierta debe sobrevivir a una interrupción del servidor. El operador puede consultar decisiones de turnos anteriores.

## 6. Objetivos y evaluación
Prioridad 1: bloquear recomendaciones basadas en ventanas incompletas. Prioridad 2: obtener una recomendación explicable a los 15 minutos. Prioridad 3: contrastar hipótesis de carga sin escribir sobre el activo. El objetivo trimestral del borrador es reducir averías imprevistas un 20 % y mantener falsas alarmas por debajo del 10 %. Se medirán averías por mil ciclos entre periodos equivalentes y revisiones descartadas sobre alertas investigadas. Se informarán numeradores, denominadores y órdenes pendientes. Si el denominador es cero, la tasa es indeterminada.

## 7. Madurez y aceptación
Objetivo de madurez: nivel 3 predictivo en laboratorio. El flujo digital corresponde a una sombra del activo simulado con retorno organizativo mediante una orden. El técnico decide la actuación física. En laboratorio el flujo es automático hasta el servicio de apoyo a decisiones. El retorno es humano y su evidencia es el cierre de una orden. En el edificio aún falta la integración física. Se propone que un mantenedor ajeno al desarrollo intente localizar la última ventana válida, diagnosticar una pérdida de conexión y cerrar una revisión sin ayuda. Registrar tiempos, dudas y cambios antes de aceptar el CONOPS en campo.

## 8. Lenguaje común
Activo significa la unidad ASC-01. Ventana significa intervalo UTC semiabierto de 900 s. Cobertura es la fracción de muestras válidas frente a las esperadas. Riesgo es una estimación condicionada al generador y al horizonte declarado. Anomalía es una desviación medible que requiere interpretación. Una orden es el registro de la decisión humana. La campaña es una secuencia observada en otro equipo.

Referencia de necesidades: Y. Búa, *Borrador de un Gemelo Digital: Ascensor*, sesión 01. Método: UIE, *Guía para la construcción de un gemelo digital*, apartados 4 y 7.
