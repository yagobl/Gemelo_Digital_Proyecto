# Asignación de decisiones de diseño
|Decisión y motivo operativo|Capacidad|Requisitos|Componente y punto de control|Prueba de aceptación|
|---|---|---|---|---|
|D01. Adquirir canales a su propia frecuencia para conservar detalle del motor y reducir tráfico.|C1|0001–0003, 0007|activo.generar, pasarela.ejecutar y validación de desplazamientos|cadencias, recorrido y contrato|
|D02. Guardar la captura antes de inferir para poder reconstruir un diagnóstico.|C1|0004–0006|archivo.ingerir, clave de inicio y huella|persistencia, conflicto y reintento|
|D03. Inhibir el cálculo cuando la información sea insuficiente.|C1|0008–0010|diagnostico.resumir y archivo.estado|calidad, corte, codigo_sensor, reloj|
|D04. Aplicar el mismo modelo a los tres perfiles para comparar una variable cada vez.|C2, C4|0011–0012, 0017–0018|diagnostico.decision|riesgo, plazos y escenarios|
|D05. Asociar la intervención a la pieza instalada para poder reconstruir el mantenimiento al sustituirla.|C2, C3|0013–0016|maqueta.gltf, archivo.registrar, servidor.servicio|maqueta, roles, orden, programacion y cierre|
|D06. Separar temporalmente la campaña real para medir error en datos posteriores.|C5|0019–0020|puerta.evaluar|puerta y comparación con persistencia|
|D07. Recuperar estado en otro proceso y desplegar en un segundo host.|C6|0021–0022|archivo.copiar y Compose|copia, comprobación HTTP en Linux y ensayo de piloto TLS|
|D08. Confirmar precisión instrumental e impacto por exposición antes de extrapolar al edificio.|C2, C5|0023–0024|campo.comparar y campo.trimestre|Pendiente de registros pareados y partes del edificio|
Tabla 20. Trazabilidad de decisiones. Los identificadores numéricos llevan el prefijo REQ-. Fuente: diseño ASC-01. Para rastrear un resultado en sentido inverso consultar las fichas individuales y su campo «Origen».
