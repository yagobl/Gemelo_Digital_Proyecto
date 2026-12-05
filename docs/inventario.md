# Elementos de configuración del laboratorio
|Elemento físico de referencia|Instancia construida|Parámetros que fijan el as-built|Comprobación de aceptación|
|---|---|---|---|
|Ascensor, guías, motor, cabina y puerta|Activo virtual ASC-01; series de pieza SIM-G01, SIM-G02, SIM-M01, SIM-C01, SIM-P01|Revisión geométrica LAB-1. Cinemática MOD-001 v1.0, L=15 m y T=20 s.|Extremos y puntos intermedios de la trayectoria, inventario de tags, visita vinculada a SIM-M01.|
|Captadores de tracción, posición y ciclos|Instrumentos virtuales de activo.py|Contrato v2 y reloj UTC lógico común. Escalas del catálogo. Firmware físico y certificados de calibración pendientes de instalación.|Inyección de valor fuera de rango, fallo Q y fallo K. Contraste de referencia en campo pendiente.|
|Equipo de borde|Host Linux en CI, proceso plataforma en contenedor|Base persistente SQLite. Directorio var y copia con SQLite Backup.|Restauración en base nueva y relectura de la misma orden.|
|Puesto de mantenimiento|Navegador Chromium independiente|Interfaz servida por el borde. Perfil piloto exige certificado de cliente.|Consulta de las curvas y recuperación del expediente por API.|
Tabla 21. Descomposición hardware y configuración de referencia. Fuente: glTF, Dockerfile y pruebas de laboratorio.
|Unidad software|Entrada / salida|Dependencia o contrato|
|---|---|---|
|Generador y conector|Estado sintético / lote con fecha y V/Q/K|HTTP POST con acuse después de confirmar el lote|
|Archivo de borde|Lote aceptado / JSON persistente y huella|Transacción SQLite, inicio único por activo|
|Motor de diagnóstico|Captura válida / riesgo y plazo por escenario|Cinco tags; cuatro rasgos tras control de calidad|
|Gestión de intervenciones|Decisión del operador / expediente vinculado a serie|Autorización de rol y lectura de la maqueta instalada|
|Adaptador de campaña|CSV a 4 Hz / serie relativa y métricas|Separación por orden temporal, huella y 139 pares de prueba|
Tabla 22. Descomposición software y contratos internos. Fuente: módulos de ASC-01.
