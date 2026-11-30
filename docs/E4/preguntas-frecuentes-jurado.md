# Banco de Preguntas Cruzadas y Defensas Técnicas · Demo Day
## Preparación para los 5 Minutos de Preguntas del Jurado Docente

Este documento recopila las **10 preguntas más probables y difíciles** que el jurado evaluador de Ingeniería de Datos y Calidad de Software formulará durante los 5 minutos de preguntas cruzadas, con las respuestas técnicas precisas y fundamentadas en el código del repositorio.

---

### Pregunta 1: Arquitectura y Calidad de Datos
**Jurado:** *"¿Por qué implementaron una cuarentena en lugar de simplemente filtrar o descartar los registros que no cumplían el esquema de Pandera con `dropna()`?"*

**Respuesta Técnica:**
> "Descartar datos silenciosamente con `dropna()` es una pésima práctica en ingeniería de datos porque induce sesgos de atrición y oculta fallos de ingesta o cambios imprevistos en las APIs proveedoras. En nuestro observatorio, la función `validar_con_cuarentena()` en `src/silver/calidad.py` captura los fallos de Pandera con `lazy=True`. Los registros anómalos son segregados automáticamente a `data/cuarentena/` conservando el motivo exacto del fallo, la regla rota, la etapa y un timestamp UTC. Esto permite hacer auditoría forense sin contaminar las capas analíticas y sin perder trazabilidad."

---

### Pregunta 2: Privacidad y Legislación
**Jurado:** *"El censo DENUE de INEGI es información pública. ¿Por qué se tomaron la molestia de anonimizar los nombres de los establecimientos?"*

**Respuesta Técnica:**
> "Aunque el DENUE es un censo público, en las microempresas mexicanas la razón social o el nombre comercial con frecuencia coincide con el nombre de una persona física (por ejemplo, 'Ferretería y Agroquímicos Juan Pérez'). Si nosotros asociamos el nombre de una persona física con un perfil de alta vulnerabilidad a ransomware, estaríamos vulnerando la Ley Federal de Protección de Datos Personales (LFPDPPP) y exponiendo a ese negocio a ataques dirigidos. Aplicamos el principio de minimización y disociación determinista (`PYME-DIST-COL-XXX`), garantizando un entorno ético de Cero Datos Personales conforme a nuestra declaración en `docs/etica-datos.md`."

---

### Pregunta 3: Sesgos y Representatividad
**Jurado:** *"¿Cómo manejan el sesgo de que las fuentes como NVD solo reportan vulnerabilidades divulgadas y CISA KEV solo exploits conocidos?"*

**Respuesta Técnica:**
> "Ese es el clásico sesgo de reporte y supervivencia. Lo mitigamos y documentamos explícitamente en el Datasheet:
> 1. Reconocemos que el observatorio mide la *exposición teórica del parque tecnológico*, no intrusiones consumadas.
> 2. Cruzamos NVD con CISA KEV mediante la variable `en_kev` y `dias_a_kev`, diferenciando vulnerabilidades teóricas de aquellas que han sido armadas en ataques reales y ransomware.
> 3. Implementamos diagnóstico formal de valores faltantes (pruebas de Little y regresión logística), concluyendo que los CVSS faltantes corresponden a un mecanismo MAR (Missing at Random) dependiente del estado `vuln_status` de NVD, lo que justificó la imputación por medianas condicionadas por grupo."

---

### Pregunta 4: Proyección Espacial
**Jurado:** *"¿Por qué fue necesario reproyectar las coordenadas de WGS84 a UTM Zona 13N en GeoPandas para calcular la distancia a la capital?"*

**Respuesta Técnica:**
> "El datum WGS84 (`EPSG:4326`) expresa coordenadas en grados angulares de latitud y longitud. Calcular una distancia euclidiana pitagórica en grados induce un error severo porque un grado de longitud en el ecuador no mide lo mismo que un grado en Colima debido a la curvatura de la Tierra. Al proyectar con GeoPandas a UTM Zona 13N (`EPSG:32613`), trasladamos las coordenadas a un plano métrico conforme donde cada unidad equivale exactamente a un metro terrestre, permitiendo cálculos euclidianos rigurosos y exactos de distancia a los centros logísticos."

---

### Pregunta 5: Optimización de Rendimiento
**Jurado:** *"En el benchmark reportan que la discretización vectorizada fue más rápida en Capa Oro pero ligeramente más lenta en Silver. ¿Por qué ocurre esto y cómo lo justifican?"*

**Respuesta Técnica:**
> "Es una excelente observación de ingeniería de bajo nivel. En Capa Oro, la clasificación de riesgo involucra múltiples condiciones booleanas compuestas sobre varias columnas (`conteo_kev`, `cves_criticos`, `cvss_max`, `total_cves`). Iterar fila por fila con `.apply(axis=1)` en Pandas empaqueta 366 Series de Python, lo que genera un gran overhead; allí `np.select` logró una aceleración de **3.54x (+65.6 % más rápido)**.
> Por el contrario, en Capa Silver la función era un escalar simple sobre una sola columna de 689 filas. El costo fijo de inicializar los arreglos NumPy y evaluar las máscaras booleanas es de fracciones de milisegundo, lo que en muestras diminutas genera un micro-overhead. Sin embargo, en escenarios industriales de millones de registros, la vectorización es asintóticamente superior."

---

### Pregunta 6: Almacenamiento Columnar Parquet
**Jurado:** *"¿Por qué decidieron publicar los datasets en formatos duales CSV y Parquet en lugar de elegir solo uno?"*

**Respuesta Técnica:**
> "Por un balance deliberado entre interoperabilidad humana y eficiencia computacional.
> - El **CSV** permite que un tomador de decisiones o funcionario público abra el archivo de inmediato en Microsoft Excel o Google Sheets sin necesidad de librerías especializadas.
> - El **Apache Parquet con compresión Snappy** reduce el almacenamiento en un **76.8 %** y almacena los metadatos de esquema, tipos y estadísticas de bloque, acelerando la lectura analítica en Python, R o Spark en **2.56x** y preservando tipos categóricos y precisión numérica sin pérdida por parseo de texto."

---

### Pregunta 7: Linaje Criptográfico
**Jurado:** *"¿Cómo demuestran que el linaje de la Capa Oro es 100 % verificable hasta la Capa Bronce?"*

**Respuesta Técnica:**
> "Cada registro en Capa Oro contiene las columnas `archivos_origen_bronce`, `fecha_ingesta_bronce`, `sha256_origen_bronce` y la clave determinista:
> $$\text{id\_linaje} = \text{SHA-256}(\text{grupo} \parallel \text{periodo} \parallel \text{sha256\_bronce})[:16]$$
> Además, generamos la tabla `data/gold/trazabilidad_cve_oro.csv`, donde los 2,019 registros de vulnerabilidades tienen una correspondencia uno a uno con el nombre del paquete `.json.gz` crudo y el timestamp en que fue descargado por GitHub Actions. Si recalculamos el hash del archivo crudo, coincide bit a bit con el registrado en el linaje."

---

### Pregunta 8: Tratamiento de Datos Atípicos
**Jurado:** *"¿Por qué utilizaron Winsorización para los atípicos en lugar de eliminarlos del dataset?"*

**Respuesta Técnica:**
> "Eliminar atípicos en ciberseguridad es un grave error conceptual: los meses con picos de vulnerabilidades (por ejemplo, el descubrimiento de una falla crítica zero-day en Microsoft o routers) representan la verdadera amenaza cibernética. Si borramos esas filas, deformamos la realidad histórica.
> Por ello, mantuvimos la columna original `total_cves` para análisis forense y creamos `total_cves_tratado`, donde winsorizamos al límite superior de Tukey ($Q_3 + 1.5 \times \text{IQR}$). Esto estabiliza la varianza para futuros modelos de pronóstico (como ARIMA o Prophet) sin perder la fila del mes."

---

### Pregunta 9: Modelo de Negocio y Sostenibilidad
**Jurado:** *"Este proyecto es un excelente ejercicio académico, pero si terminan la carrera, ¿quién paga los servidores y cómo se mantiene con vida?"*

**Respuesta Técnica:**
> "El observatorio fue diseñado con un costo marginal cercano a cero mediante una arquitectura serverless: GitHub Actions ejecuta la ingesta semanal gratuita y GitHub Pages aloja los mapas y datasets abiertos.
> Para monetizar y expandir el proyecto:
> 1. **Modelo B2B Freemium:** La información macro y el dataset abierto son libres bajo CC BY 4.0; pero el servicio de alertas tempranas personalizadas por modelo específico de router o versión de CONTPAQi se comercializa como suscripción mensual para PYMES y agremiados de CANACINTRA y COPARMEX.
> 2. **Servicio para Aseguradoras y Bancos:** Venta de reportes de riesgo tecnológico sectorial para fijar primas de pólizas de ciberseguro en el occidente del país."

---

### Pregunta 10: Validación y Pruebas Unitarias
**Jurado:** *"¿Cómo aseguran que los extractores no fallen cuando cambien las APIs del NIST o INEGI?"*

**Respuesta Técnica:**
> "Contamos con una suite de **26 pruebas unitarias automatizadas** que corren en cada commit mediante CI/CD. Las pruebas operan en un entorno aislado con mocks y datos sintéticos inyectados sin tocar la red, verificando la resiliencia a timeouts, códigos HTTP anómalos y respuestas JSON corruptas. Si una API externa modifica su estructura, la Puerta de Calidad Pandera intercepta el cambio, desvía la carga a cuarentena y alerta en GitHub Actions antes de corromper la Capa Silver o la Capa Oro."
