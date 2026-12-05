# Verificación, validación y aceptación
## Configuración y método
Las pruebas de laboratorio crean bases nuevas, generan capturas deterministas y lanzan HTTP en un puerto libre. La prueba de roles efectúa una escritura autorizada, intenta una operación con la clave equivocada y completa una intervención. La prueba externa comprueba cuatro ventanas consecutivas con procesos en contenedores en otro equipo. El consumidor de prueba solo usa la API pública.
Evidencia independiente de despliegue: [GitHub Actions, ensayo Linux 47096386753](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions/runs/47096386753), revisión 0964418. Ensayo posterior del contrato v2 y del proxy TLS mutuo: [ejecución 47513997367](https://github.com/yagobl/Gemelo_Digital_Proyecto/actions/runs/47513997367). El trabajo terminó correctamente. Ejecutar python -m unittest -v para las pruebas locales y python comprobar_despliegue.py con la plataforma y el productor en marcha para el ensayo externo.
## Matriz de verificación
|Requisito|Capacidad|Componente|Caso|Método|Lugar|Resultado|
|---|---|---|---|---|---|---|
|REQ-0001|C1|activo|cadencias|Test|Laboratorio|900/180 muestras por tag según periodo|
|REQ-0002|C1|activo|recorrido|Test|Laboratorio|Extremos observados de 0 y 15 m|
|REQ-0003|C1|pasarela|contrato|Test|Laboratorio|Cuatro cargas inválidas rechazadas|
|REQ-0004|C1|plataforma|persistencia|Test|Laboratorio|El crudo coincide y reconstruye el informe|
|REQ-0005|C1|plataforma|reintento|Test|Laboratorio|Una ventana tras dos envíos|
|REQ-0006|C1|plataforma|conflicto|Test|Laboratorio|Captura contradictoria rechazada|
|REQ-0007|C1|calidad|cadencias|Test|Laboratorio|Cinco coberturas iguales a uno en modo normal|
|REQ-0008|C1|calidad|calidad|Test|Laboratorio|898/900 lecturas válidas tras dos defectos|
|REQ-0009|C1|calidad|corte|Test|Laboratorio|Corte total y parcial inhiben escenarios|
|REQ-0010|C1|servicio|reloj|Test|Laboratorio|A 15 s activo, a 16 s sin enlace|
|REQ-0011|C2|diagnóstico|riesgo|Test|Laboratorio|Brier 0,0440 y salidas acotadas|
|REQ-0012|C2|diagnóstico|plazos|Test|Laboratorio|168 h en normal y 4 h en desgaste|
|REQ-0013|C2|maqueta|maqueta|Test|Laboratorio|Cinco vínculos únicos coinciden con el glTF|
|REQ-0014|C3|órdenes|roles|Test|Laboratorio|HTTP 403 al abrir orden con rol pasarela|
|REQ-0015|C3|órdenes|orden|Test|Laboratorio|Una única apertura, corte rechazado|
|REQ-0016|C3|órdenes|cierre|Test|Laboratorio|Cierre con fecha. Repetición rechazada|
|REQ-0017|C4|escenarios|escenarios|Test|Laboratorio|Factor 1,15 sin variar los otros tres rasgos|
|REQ-0018|C4|escenarios|escenarios|Test|Laboratorio|Factor 1,30 sin variar los otros tres rasgos|
|REQ-0019|C5|puerta|puerta|Test|Laboratorio|325 pares de ajuste y 139 de prueba|
|REQ-0020|C5|puerta|puerta|Test|Laboratorio|MAE 1,8631 dB y RMSE 5,6639 dB|
|REQ-0021|C6|archivo|copia|Test|Laboratorio|Copia restaurada da el mismo estado|
|REQ-0022|C6|despliegue|compose|Demostración|Linux CI|Linux reconstruye los dos procesos y recupera tras corte|
|REQ-0023|C2|explotación|campo|Análisis|Edificio|Pendiente de dos trimestres y partes confirmados|
|REQ-0024|C5|instrumentación|campo|Análisis|Edificio|Pendiente de adquisición pareada y referencia|
Tabla 10. Evidencia por obligación. El nombre del caso remite a test_sistema.Laboratorio.test_<caso>. compose remite al flujo de GitHub Actions y campo al procedimiento siguiente.
## Protocolo de campo y tratamiento de discrepancias
Instalar dos instrumentos independientes y sincronizar las fechas con el mismo origen UTC. Medir viajes ascendentes, descendentes y reposo a baja y alta ocupación. Guardar periodo, carga conocida, número de serie, calibración e incertidumbre de la referencia. Exportar dos CSV con encabezado utc,tag,valor y la misma representación UTC para cada instante. Ejecutar python campo.py medidas instrumento.csv referencia.csv. El programa empareja por fecha y tag, cuenta ausencias, informa del mayor error absoluto y de las observaciones fuera del 5 %.
Si la referencia vale cero, el criterio relativo exige coincidencia. Acordar antes de medir una tolerancia absoluta según la incertidumbre del instrumento si interesa modificar esa regla. Un emparejamiento incompleto requiere revisar reloj y cadencia antes de atribuir el error al sensor. Conservar los dos ficheros y la salida sin reemplazar medidas conflictivas.
La eficacia exige seguimiento de dos periodos comparables. Los argumentos de python campo.py trimestre son averías base, ciclos base, averías actuales, ciclos actuales, alertas descartadas y alertas revisadas. Ejemplo aritmético: 10 1000 8 1000 9 100 produce reducción del 20 % y falsas del 9 %. Un denominador nulo queda indeterminado. Documentar además los avisos pendientes y sesgos por cambio de ocupación o reparaciones.
## Dictamen de madurez
Nivel 3 predictivo en laboratorio según la tabla 2.1 de la guía. Hay recomendaciones regladas con un responsable humano. El plazo depende de umbrales y carece de optimización demostrada de costes o recursos. El edificio real sigue pendiente de instrumentación. La evidencia de puerta valida una magnitud medida en otro ascensor. El contraste del CONOPS con un mantenedor externo queda pendiente.
