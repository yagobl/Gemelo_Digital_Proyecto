# Gemelo digital de un ascensor residencial
[![Pruebas y despliegue Linux](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions/workflows/verificar.yml/badge.svg)](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions/workflows/verificar.yml)

ASC-01 ayuda al responsable de mantenimiento a decidir cada 15 minutos si adelanta una visita. El simulador produce vibración, corriente, temperatura, posición y ciclos. La plataforma conserva la captura original, comprueba su calidad y calcula la prioridad de revisión. El operador puede comparar escenarios, programar la visita y cerrar el expediente con el hallazgo.

**[Índice de entregables del capítulo 7 y evidencias por criterio](entrega/README.md)** · **[Abrir la memoria técnica ilustrada (PDF, 57 páginas)](entrega/Memoria_tecnica_ASC01.pdf)** · [Matriz de requisitos y resultados](docs/verificacion.md) · [Cuaderno de experimentos reproducibles](docs/laboratorio.md)

## Puesta en marcha
Desde la raíz del repositorio, con Docker y Compose v2:
```sh
docker compose up --build -d --wait
```
Abrir [el panel de mantenimiento local](http://127.0.0.1:8080). Cada ocho segundos se publica un cuarto de hora de tiempo simulado. Las primeras cuatro ventanas muestran operación nominal, desgaste, pérdida de observaciones y recuperación. Seleccionar una ventana conserva su contexto mientras siguen llegando datos. La credencial de operador en el laboratorio es `laboratorio-operador`. Se puede sustituir mediante `ASC_OPERADOR` y la de adquisición mediante `ASC_INGESTA`.

En una ventana con desgaste, consultar el componente y la calidad de sus señales, comparar los escenarios de vibración +15 % y ciclos +30 %, introducir un motivo y abrir la orden. El plazo sugerido se puede sustituir por una fecha UTC. Registrar un hallazgo para cerrar. En la sección de telemetría se puede representar cualquiera de los canales y descargar las observaciones originales.

Para detener el sistema conservando el histórico:
```sh
docker compose down
```
Con Python 3.12 también se puede arrancar sin contenedores: ejecutar `python servidor.py` en una terminal y `python pasarela.py` en otra. La aplicación usa la biblioteca estándar. Las copias, restauraciones, controles de acceso y alternativas de despliegue están en el [manual de operación](docs/operacion.md).

## Resultados de validación
|Pregunta|Evidencia|Resultado|
|---|---|---|
|¿El modelo de puerta anticipa la vibración observada?|466 minutos de una campaña pública de ascensor, con 139 pares de prueba posteriores al ajuste|MAE de 1,86 dB. Repetir la última observación obtiene 1,32 dB.|
|¿El clasificador distingue perfiles de tracción en laboratorio?|2.000 perfiles sintéticos reservados|Brier de 0,0440 frente a 0,1511 para prevalencia constante.|
|¿Qué ocurre si falta un instrumento?|Se eliminan progresivamente lecturas térmicas entre las 180 esperadas|9 ausencias mantienen el 95 % mínimo. Con 10 se suspende la estimación.|
|¿Funciona fuera del equipo de desarrollo?|GitHub Actions construye dos contenedores en Linux y verifica cuatro estados sucesivos|[Historial de ejecuciones](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions).|

La campaña de puerta procede de Axenie y Bortoli. El modelo de tracción usa fallos simulados. Verificar el ±5 % instrumental y los objetivos trimestrales del edificio requiere medidas pareadas y partes reales de mantenimiento. [Procedencia de la campaña](evidencia/README.md) · [Protocolo de campo](docs/implantacion.md).

## Documentación de ingeniería

La [campaña simulada de operación](evidencia/campana_simulada/README.md) incluye 181 jornadas, las decisiones del diagnóstico y una prueba de deriva instrumental. En el trimestre piloto se descartaron cinco de siete alertas urgentes. La [comparación independiente de tracción](evidencia/comparacion_traccion/README.md) evalúa tres reglas en un segundo año simulado.

|Entregable|Contenido|
|---|---|
|[CONOPS](docs/conops.md) y [aceptación del piloto](docs/implantacion.md)|Usuarios, vista operacional, capacidades, madurez, objetivos y contraste externo|
|[Especificación de requisitos](docs/requisitos.md)|24 requisitos con prioridad, componente, origen y caso de verificación|
|[Diseño del sistema](docs/diseno.md)|Arquitectura física y lógica, decisiones, alternativas, ejecución y fallos|
|[Interfaces](docs/interfaces.md) y [contratos operativos](docs/contratos_operativos.md)|Catálogo, temporización, protocolos, calidad, permisos, respuestas y ejemplos|
|[Maqueta](maqueta.gltf) y [control de configuración](docs/maqueta.md)|Jerarquía glTF, piezas identificadas y vínculo con los canales del panel|
|[Fichas de modelo](docs/modelos.md) y [evidencias](evidencia/)|Cinemática, diagnóstico gaussiano y modelo temporal de puerta|
|[Verificación](docs/verificacion.md), [laboratorio](docs/laboratorio.md) y [sostenimiento](docs/operacion.md)|Pruebas, ensayos de sensibilidad, respaldo, restauración y responsables|

## Reproducir los resultados
```sh
python -m unittest -v
python diagnostico.py
python puerta.py
python ensayos.py
```
Con el despliegue completo en marcha, `python comprobar_despliegue.py` comprueba normalidad, alarma, corte y recuperación usando la API. Con Chrome o Chromium instalado, `python herramientas/probar_panel.py` ensaya la interfaz en una base temporal independiente. Para generar la memoria, instalar ReportLab y pypdf en un entorno editorial y ejecutar `python herramientas/publicar.py`.

![Panel del ascensor renderizado en Chromium](evidencia/panel_operativo.png)
