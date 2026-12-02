# Datasheet for Datasets: Observatorio de Ciberseguridad e Infraestructura PYME de Colima

*Documento estandarizado de acuerdo con las directrices de Gebru et al. (Communications of the ACM, 2021)*

---

## 1. Motivación (Motivation)

### ¿Para qué propósito fue creado el dataset?
Este dataset fue creado para cerrar la brecha de información empírica respecto a la exposición y riesgo de ciberseguridad que enfrentan las Pequeñas y Medianas Empresas (PYMES) en el estado de Colima, México, enfocándose en la infraestructura tecnológica crítica del sector agroindustrial y de distribución química. Proporciona series temporales agregadas (2021-2026) y perfiles geoespaciales a nivel municipal listos para tareas de pronóstico, planeación preventiva de ciberdefensa y formulación de políticas públicas de protección digital.

### ¿Quién creó el dataset y en nombre de qué entidad?
El dataset fue diseñado, desarrollado y curado por **Diego Vargas**, como parte del proyecto de investigación y desarrollo *Observatorio de Infraestructura y Ciberseguridad para PYMES en Colima*.

### ¿Quién financió la creación del dataset?
El proyecto se desarrolló con fines académicos y de investigación abierta sin financiamiento comercial externo. Las consultas a fuentes gubernamentales primarias (NIST NVD, CISA KEV e INEGI DENUE) se efectuaron mediante niveles gratuitos y públicos autorizados.

---

## 2. Composición (Composition)

### ¿Qué representan las instancias (filas/registros)?
El dataset publicado comprende tres colecciones complementarias interrelacionadas mediante identificadores de linaje criptográfico:

1. **`observatorio_pymes_ciberseguridad_colima` (Series Temporales Mensuales):**
   - **Instancia:** Una agregación mensual (periodo `YYYY-MM`) del estado de vulnerabilidad para una de las 6 familias tecnológicas de infraestructura PYME.
   - **Total de instancias:** 366 registros (61 meses $\times$ 6 grupos tecnológicos, periodo noviembre 2021 a noviembre 2026).
   - **Variables clave:** Conteo de CVEs, conteo de vulnerabilidades con exploit activo en CISA KEV, incidentes de ransomware documentados, promedios CVSS base, series tratadas contra atípicos (IQR y MAD), transformaciones Min-Max y Z-Score, nivel de riesgo mensual discretizado y hash SHA-256 de linaje a Capa Bronce.

2. **`observatorio_pymes_geoespacial_colima` (Directorio Geoespacial de Unidades Económicas):**
   - **Instancia:** Un establecimiento económico perteneciente a la cadena de suministro agroquímica y distribución mayorista en el estado de Colima.
   - **Total de instancias:** 119 unidades económicas verificadas en los 10 municipios del estado.
   - **Variables clave:** Seudónimo disociado (`PYME-DIST-COL-XXX`), código de actividad SCIAN (464111), estrato de personal ocupado, municipio, código municipal (1 al 10), coordenadas geográficas proyectadas (WGS84 EPSG:4326 y UTM Zona 13N EPSG:32613), distancia euclidiana al centro neurálgico comercial de la capital (en km) y hash de linaje.

3. **`observatorio_pymes_municipios_riesgo` (Resumen Municipal Agregado):**
   - **Instancia:** Uno de los 10 municipios del estado de Colima.
   - **Total de instancias:** 10 registros.
   - **Variables clave:** Total de unidades económicas, distribución por estrato (micro, pequeñas, medianas), porcentaje de concentración estatal, coordenadas del centroide geográfico y linaje de ingesta.

### Diccionario de Datos Estandarizado

#### Tabla A: `observatorio_pymes_ciberseguridad_colima` (366 filas $\times$ 27 columnas)

| Columna | Tipo de Dato | Rango / Valores Válidos | Descripción |
| :--- | :--- | :--- | :--- |
| `grupo` | `string` / `category` | `modems_red`, `camaras_ip`, `windows_office`, `impresoras_hp`, `contpaqi`, `soporte_remoto` | Clave tecnológica de infraestructura PYME. |
| `macro_categoria` | `string` / `category` | `Infraestructura_Red`, `Puesto_Trabajo`, `Operacion_Negocio` | Agrupación taxonómica de alto nivel. |
| `periodo` | `string` | `2021-11` a `2026-11` | Mes analizado en formato ISO 8601 (`YYYY-MM`). |
| `anio` | `int16` | 2021 - 2026 | Año calendario. |
| `trimestre` | `string` / `category` | `Q1`, `Q2`, `Q3`, `Q4` | Trimestre financiero/operativo. |
| `mes_num` | `int8` | 1 - 12 | Número de mes. |
| `total_cves` | `int16` | $\ge 0$ | Total de vulnerabilidades reportadas en el mes para el grupo. |
| `total_cves_tratado` | `float32` | $\ge 0.0$ | Serie winsorizada en umbral superior $Q_3 + 1.5 \times \text{IQR}$. |
| `cves_criticos` | `int16` | $\ge 0$ | Vulnerabilidades con severidad CVSS $\ge 9.0$. |
| `cves_altos` | `int16` | $\ge 0$ | Vulnerabilidades con severidad $7.0 \le \text{CVSS} < 9.0$. |
| `cves_medios` | `int16` | $\ge 0$ | Vulnerabilidades con severidad $4.0 \le \text{CVSS} < 7.0$. |
| `cves_bajos` | `int16` | $\ge 0$ | Vulnerabilidades con severidad $\text{CVSS} < 4.0$. |
| `cvss_promedio` | `float32` | 0.0 - 10.0 | Media aritmética de severidad CVSS base mensual. |
| `cvss_max` | `float32` | 0.0 - 10.0 | Puntuación máxima CVSS registrada en el mes. |
| `conteo_kev` | `int16` | $\ge 0$ | CVEs del mes presentes en el catálogo CISA KEV. |
| `conteo_kev_catalogo` | `int16` | $\ge 0$ | Explotaciones activas del catálogo histórico añadidas en el periodo. |
| `conteo_ransomware` | `int16` | $\ge 0$ | Explotaciones documentadas en campañas de ransomware conocidas. |
| `total_cves_minmax` | `float32` | 0.0 - 1.0 | Escalamiento Min-Max intra-grupo de volumen de vulnerabilidades. |
| `cvss_promedio_minmax`| `float32` | 0.0 - 1.0 | Escalamiento Min-Max intra-grupo de severidad CVSS. |
| `total_cves_zscore` | `float32` | $-\infty$ a $+\infty$ | Normalización estándar $Z = (X - \mu) / \sigma$ intra-grupo. |
| `cvss_promedio_zscore`| `float32` | $-\infty$ a $+\infty$ | Normalización estándar $Z$ de severidad intra-grupo. |
| `es_atipico_iqr` | `bool` | `True`, `False` | Bandera booleana de atípico por criterio de Tukey ($1.5 \times \text{IQR}$). |
| `es_atipico_mad` | `bool` | `True`, `False` | Bandera booleana de atípico por Z-Score robusto ($|\text{MAD}| > 3.5$). |
| `nivel_riesgo_mensual`| `string` / `category` | `Sin_Exposicion`, `Bajo`, `Medio`, `Alto`, `Critico` | Categoría ordinal de riesgo compuesto. |
| `archivos_origen_bronce`| `string` | Rutas relativas | Trazabilidad de archivos crudos en Capa Bronce. |
| `fecha_ingesta_bronce` | `string` | ISO 8601 UTC | Marca temporal de ingesta de la fuente primaria. |
| `id_linaje` | `string` | Hash SHA-256 (16c) | Identificador criptográfico de procedencia verificable. |

#### Tabla B: `observatorio_pymes_geoespacial_colima` (119 filas $\times$ 14 columnas)

| Columna | Tipo de Dato | Rango / Valores Válidos | Descripción |
| :--- | :--- | :--- | :--- |
| `pyme_id` | `string` | `PYME-DIST-COL-001` a `119` | Seudónimo disociado determinista (Cero Datos Personales). |
| `clee` | `string` | Alfanumérico INEGI | Clave de Establecimiento para enlace estadístico oficial. |
| `codigo_act` | `int32` | 464111 | Código SCIAN: Comercio al por mayor de fertilizantes y plaguicidas. |
| `nombre_act` | `string` | Texto descriptivo | Descripción de la actividad económica oficial INEGI. |
| `estrato_personal` | `string` / `category` | `0 a 5 personas`, `6 a 10 personas`, etc. | Estrato laboral del establecimiento. |
| `municipio` | `string` / `category` | 10 municipios de Colima | Nombre oficial del municipio. |
| `cve_mun` | `int8` | 1 - 10 | Clave geoestadística municipal de Colima. |
| `latitud` | `float32` | 18.5 a 19.6 | Coordenada geográfica decimal latitud (WGS84). |
| `longitud` | `float32` | -104.5 a -103.4 | Coordenada geográfica decimal longitud (WGS84). |
| `distancia_centro_km` | `float32` | $\ge 0.0$ | Distancia euclidiana calculada mediante proyección UTM 13N al centro neurálgico de la capital Colima. |
| `archivo_origen_bronce`| `string` | `denue/denue_colima_quimicos.json.gz` | Archivo crudo de ingesta en Capa Bronce. |
| `fecha_ingesta_bronce_utc`| `string` | ISO 8601 UTC | Marca temporal de captura en Capa Bronce. |
| `sha256_origen_bronce` | `string` | Hash SHA-256 | Hash de integridad del archivo fuente. |
| `id_linaje` | `string` | Hash SHA-256 (16c) | Clave única de auditoría de procedencia. |

### ¿El dataset contiene datos sensibles o de identificación personal (PII)?
**No. El dataset cumple estrictamente la política de Cero Datos Personales:**
- Se eliminaron todos los nombres comerciales, razones sociales, nombres de propietarios, números de teléfono, correos electrónicos y direcciones postales específicas de las unidades económicas.
- Se implementó una disociación mediante seudónimos deterministas estables (`PYME-DIST-COL-XXX`).
- Los datos geoespaciales representan coordenadas físicas de establecimientos comerciales abiertos al público registradas en el DENUE, sin vincularse jamás a individuos particulares.

---

## 3. Proceso de Recolección (Collection Process)

### ¿Cómo se recolectaron los datos?
1. **National Vulnerability Database (NVD - NIST):**
   - Protocolo: API REST pública v2.0 (`https://services.nvd.nist.gov/rest/json/cves/2.0`).
   - Mecanismo: Ventanas temporales quincenales/mensuales de ingesta incremental con verificación de cabeceras HTTP, reintentos exponenciales y almacenamiento comprimido con metadatos `.meta.json`.
2. **Known Exploited Vulnerabilities Catalog (CISA KEV):**
   - Protocolo: Data Feed JSON oficial (`https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json`).
   - Mecanismo: Descarga versionada con cálculo de huella SHA-256 y parseo de marcas de tiempo e indicadores de ransomware.
3. **Directorio Estadístico Nacional de Unidades Económicas (DENUE - INEGI):**
   - Protocolo: API de consulta geográfica v1.0 (`https://www.inegi.org.mx/app/api/denue/v1/consulta/`).
   - Mecanismo: Extracción acotada por coordenadas circulares y claves geoestadísticas de los 10 municipios de la entidad federativa `06` (Colima) para la actividad SCIAN `464111`.

### Cumplimiento Ético, Limitaciones Reales y Justificación Técnica de Fuentes
- Las descargas se apegan estrictamente a los términos de uso y directrices de `robots.txt` documentados exhaustivamente en [`docs/etica-datos.md`](file:///c:/Dev2/observatorio-pymes/observatorio-pymes/docs/etica-datos.md). Ningún dato fue obtenido mediante elusión de controles de acceso ni scraping invasivo.

| Fuente Especializada | ¿Por qué esta fuente y no otra? | Estructura entregada | Transformación mínima requerida | Limitaciones reales y Rate Limits |
| :--- | :--- | :--- | :--- | :--- |
| **NIST NVD API 2.0** | Estándar autoritativo oficial y gratuito del gobierno de EE. UU. para CVEs y puntajes CVSS v3.1/v2.0, sin requerir licencias comerciales. | JSON paginado (`vulnerabilities[].cve`) con fechas ISO, métricas CVSS, CWE y descripciones. | Ventanas $\le 119$ días, deduplicación por `lastModified`, imputación condicional (MAR) y mapeo a 6 grupos PYME. | Ventana máxima de 120 días por consulta; límite de 5 req/30s sin API key (pausa 6.5s) o 50 req/30s con `NVD_API_KEY`. |
| **CISA KEV Catalog** | Único catálogo gubernamental verificado de vulnerabilidades con **explotación activa confirmada** (Directiva BOD 22-01), evitando ruido de exploits teóricos. | JSON plano (`vulnerabilities[]`) con `cveID`, `dateAdded` y `knownRansomwareCampaignUse`. | Parseo de fechas ISO (`dateAdded`) y cruce determinista por `cveID` para derivar la serie temporal mensual. | Refleja prioridad de infraestructura federal/crítica de EE. UU.; actualizaciones no en tiempo real sino según boletines CISA. |
| **INEGI DENUE API v1.0** | Fuente estadística oficial del Estado mexicano para unidades económicas registradas, con coordenadas geográficas y código SCIAN verificable. | JSON/CSV tabular de establecimientos con `CLEE`, `codigo_act`, estrato laboral y lat/lon (WGS84). | Eliminación estricta de PII (razón social, teléfono, correo), seudonimización (`PYME-DIST-COL-XXX`) y reproyección UTM 13N (`EPSG:32613`). | Actualización censal periódica (no diaria); posibles rezagos en altas/bajas recientes de microempresas y cobertura exclusiva formal. |

---

## 4. Preprocesamiento, Limpieza y Puerta de Calidad (Preprocessing)

### Transformaciones Realizadas
1. **Deduplicación:** Eliminación de redundancias por palabra clave conservando el registro con `lastModified` más reciente.
2. **Diagnóstico Estadístico de Faltantes:** Evaluación de mecanismos MCAR, MAR y MNAR en puntajes CVSS mediante pruebas de Little, regresión logística y Kolmogorov-Smirnov.
3. **Imputación Justificada:** Imputación por mediana condicional estratificada por grupo tecnológico y marcaje explícito con bandera booleana `cvss_imputado`.
4. **Detección y Tratamiento de Atípicos:** Detección de picos atípicos mediante el rango intercuartílico (IQR) y desviación absoluta de la mediana (MAD), aplicando Winsorización en umbral superior para proteger modelos predictivos futuros.
5. **Jerarquías Conceptuales:** Desdoblamiento temporal (`anio`, `trimestre`, `mes_num`) y taxonomía tecnológica (`macro_categoria`).
6. **Optimización de Tipos:** Downcasting de precisión de punto flotante (`float64` $\rightarrow$ `float32`), reducción de enteros (`int64` $\rightarrow$ `int16`/`int8`) y conversión a tipos categóricos en columnas de baja cardinalidad.
7. **Puerta de Calidad Automática (Pandera):** Validación exhaustiva mediante esquemas formales en modo perezoso (`lazy=True`). Todo registro anómalo es segregado automáticamente a `data/cuarentena/` con documentación de la regla infringida; ningún registro se descarta silenciosamente.

---

## 5. Casos de Uso Recomendados y No Recomendados (Uses)

### Casos de Uso Recomendados:
- **Modelado predictivo y pronóstico:** Entrenamiento de modelos de series de tiempo (ARIMA, Prophet, XGBoost, LSTM) para anticipar la exposición tecnológica de PYMES.
- **Investigación académica y sectorial:** Estudios empíricos sobre la brecha de ciberseguridad en cadenas agroindustriales y PYMES regionales en México.
- **Priorización de parches y gestión de vulnerabilidades:** Identificación de tecnologías expuestas con exploits activos en ataques reales y ransomware.
- **Planeación de políticas públicas:** Desarrollo de alertas tempranas y programas de subsidio tecnológico por parte de cámaras de comercio y gobiernos estatales.

### Casos de Uso Estrictamente Prohibidos o Desaconsejados:
- **Evaluación crediticia o aseguradora de empresas individuales:** Está prohibido utilizar este dataset para negar créditos o pólizas a una empresa en particular basándose en las estadísticas de su sector.
- **Atribución de incidentes o culpas:** El dataset mide vulnerabilidades publicadas y unidades económicas formales; no mide si un establecimiento específico ha sido vulnerado o es negligente.
- **Intrusión, escaneo no autorizado o explotación:** Está terminantemente prohibido utilizar los datos geoespaciales o tecnológicos para realizar escaneos de puertos, auditorías ofensivas o ataques contra los establecimientos listados.
- **Desanonimización:** Queda prohibido cualquier intento de cruzar estos datos con registros mercantiles o padrones privados para vincular personas físicas a los identificadores seudonimizados.

---

## 6. Distribución y Licencia (Distribution)

### Formatos Disponibles
El dataset se publica en formatos duales en el directorio `data/public/`:
- **CSV (Valores separados por comas):** Máxima interoperabilidad con herramientas de hoja de cálculo (Excel, LibreOffice) y lenguajes de scripting (R, Python).
- **Apache Parquet (`.parquet` con compresión Snappy):** Formato binario columnar que reduce el espacio en disco hasta en un **76.8%** y acelera las consultas de lectura analítica hasta **2.56x**.

### Licencia Abierta
El dataset se distribuye bajo la licencia internacional **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
- **Permisos:** Compartir, copiar, redistribuir y adaptar el material para cualquier propósito, incluso comercial.
- **Condiciones:** Proporcionar la atribución correspondiente al autor y proyecto, enlazar la licencia e indicar si se realizaron modificaciones.

---

## 7. Mantenimiento y Soporte (Maintenance)

### Responsable
- **Mantenedor Principal:** Diego Vargas.
- **Repositorio Oficial:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`
- **Ciclo de Actualización:** El pipeline de extracción y validación opera de forma continua y automatizada mediante GitHub Actions (`.github/workflows/extraer.yml`).
- **Canal de Reporte:** A través de la pestaña de *Issues* del repositorio oficial de GitHub para discrepancias de esquema o anomalías de calidad.
