# Diccionario de Datos · Capa Oro (`data/gold/`)

**Proyecto:** Observatorio de Exposición Digital y Ciberseguridad de PYMES (Colima)  
**Responsable (Trabajo Individual):** Diego Vargas Pérez Arce  
**Formatos disponibles:** `.csv` (UTF-8, terminación LF) y `.parquet` (Apache Parquet con compresión Snappy)  

---

## Inventario de Tablas de la Capa Oro

| Tabla | Filas | Columnas | Completitud | Propósito Analítico |
| :--- | :---: | :---: | :---: | :--- |
| `series_mensuales` | 366 | 28 | 100.00 % | Serie mensual continua (2021-11 a 2026-11) por grupo tecnológico con métricas, atípicos, escalamiento y linaje. |
| `series_modelo` | 366 | 16 | 100.00 % | Subconjunto reducido de variables ortogonales listo para pronóstico y análisis multivariado. |
| `denue_municipios_colima` | 10 | 13 | 100.00 % | Resumen geoespacial municipal de PYMES agroquímicas de Colima (DENUE). |
| `exposicion_geo_tecnologica` | 10 | 13 | 100.00 % | Cruce territorial de exposición cibernética y densidad empresarial por municipio. |
| `trazabilidad_cve_oro` | 2,024 | 14 | 78.77 %* | Linaje granular fila por fila desde cada CVE hasta su paquete crudo en Capa Bronce. |
| `linaje_registros` | 5 | 11 | 100.00 % | Catálogo maestro de auditoría de las tablas principales Gold. |
| `metricas_optimizacion` | 8 | 6 | 100.00 % | Evidencia cuantitativa Antes vs. Después de optimización del pipeline (E3). |
| `estadistica_pronostico_modelos` | 4 | 6 | 100.00 % | Competencia Out-of-Sample de SES, Holt, Holt-Winters y ARIMA (MAE, RMSE, MAPE, AIC). |
| `estadistica_pronostico_futuro` | 6 | 5 | 100.00 % | Proyección a 6 meses (2026-12 a 2027-05) con intervalos de confianza al 95 %. |
| `experimento_2k_corridas` | 24 | 9 | 100.00 % | Corridas aleatorizadas del diseño factorial $2^3$ (3 réplicas/bloques). |
| `experimento_anova_resumen` | 4 | 5 | 90.00 %* | Tabla ANOVA de dos vías $3\times 3$ con interacción (`NaN` esperados en fila `Residual`). |
| `experimento_diseno_fraccionado` | 16 | 6 | 100.00 % | Matriz teórica completa $2^4$ y fracción principal $2^{4-1}$ ($D=ABC$). |
| `estadistica_pca_cargas` / `proyeccion` | 6 / 366 | 7 / 7 | 100.00 % | Cargas y coordenadas de componentes principales (PC1–PC3). |
| `estadistica_manova` | 8 | 7 | 100.00 % | Estadísticos multivariados (Wilks, Pillai, Hotelling-Lawley, Roy). |

*\*Nota ISO/IEC 25012:* En `trazabilidad_cve_oro.csv`, los nulos corresponden exclusivamente a las 3 columnas de KEV (`archivo_origen_kev`, `sha256_origen_kev`, `fecha_ingesta_kev_utc`) en CVEs que legítimamente no pertenecen al catálogo CISA KEV.

---

## 1. `series_mensuales.csv` / `.parquet` (366 filas $\times$ 28 columnas)

| Columna | Tipo | Rango / Dominio | Descripción |
| :--- | :--- | :--- | :--- |
| `grupo` | `category` | 6 grupos tecnológicos | Tecnología PYME (`modems_red`, `camaras_ip`, `windows_office`, `impresoras_hp`, `contpaqi`, `soporte_remoto`). |
| `macro_categoria` | `category` | 3 macro-categorías | Jerarquía superior: `Infraestructura_Red`, `Puesto_Trabajo`, `Operacion_Negocio`. |
| `periodo` | `str` | `2021-11` a `2026-11` | Mes calendario ISO 8601 (`YYYY-MM`). |
| `anio`, `mes_num`, `trimestre` | `int16`/`int8`/`cat` | 2021–2026 / 1–12 / Q1–Q4 | Jerarquía temporal derivada de `periodo`. |
| `total_cves` | `int16` | $\ge 0$ | Conteo mensual bruto de CVEs publicados para el grupo. |
| `cves_criticos`, `cves_altos`, `cves_medios`, `cves_bajos` | `int16` | $\ge 0$ | Conteo mensual estratificado por severidad CVSS (`>=9`, `7-8.9`, `4-6.9`, `<4`). |
| `cvss_promedio`, `cvss_max` | `float32` | `0.0` – `10.0` | Media y máximo mensual del puntaje CVSS en el grupo. |
| `conteo_kev`, `conteo_kev_catalogo`, `conteo_ransomware` | `int16` | $\ge 0$ | Vulnerabilidades explotadas en CISA KEV (cohorte NVD, catálogo histórico y ransomware). |
| `total_cves_tratado` | `float32` | $\ge 0.0$ | Serie winsorizada en el límite superior de Tukey ($Q_3 + 1.5 \times \text{IQR}$). |
| `es_atipico_iqr`, `es_atipico_mad` | `bool` | `True` / `False` | Indicadores booleanos de mes atípico por IQR y Z-Score robusto ($|\text{MAD}| > 3.5$). |
| `total_cves_minmax`, `cvss_promedio_minmax` | `float32` | `0.0` – `1.0` | Normalización Min-Max intra-grupo. |
| `total_cves_zscore`, `cvss_promedio_zscore` | `float32` | $\mathbb{R}$ | Estandarización Z-Score intra-grupo. |
| `nivel_riesgo_mensual` | `category` | `Sin_Exposicion` .. `Critico` | Nivel discretizado compuesto vectorizado con `np.select`. |
| `archivos_origen_bronce`, `fecha_ingesta_bronce`, `sha256_origen_bronce`, `id_linaje` | `str` | Trazable a Bronze | Metadatos de procedencia e identificador SHA-256 truncado a 16 caracteres. |

---

## 2. `series_modelo.csv` / `.parquet` (366 filas $\times$ 16 columnas)
Subconjunto reducido con las 16 columnas esenciales (`grupo`, `macro_categoria`, `periodo`, `anio`, `trimestre`, `total_cves`, `total_cves_tratado`, `total_cves_minmax`, `total_cves_zscore`, `cvss_promedio`, `conteo_kev_catalogo`, `conteo_ransomware`, `nivel_riesgo_mensual`, `archivos_origen_bronce`, `fecha_ingesta_bronce`, `id_linaje`), reduciendo redundancia en 42.9 % frente a `series_mensuales`.

---

## 3. `denue_municipios_colima.csv` / `.parquet` (10 filas $\times$ 13 columnas)

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| `municipio`, `cve_mun` | `str`, `int8` | Nombre oficial y código municipal (1–10) del estado de Colima. |
| `total_pymes` | `int16` | Total de unidades económicas del sector agroquímico/fertilizantes (SCIAN 464111). |
| `micro_0_a_5`, `pequenas_6_a_10`, `medianas_11_a_30` | `int16` | Desglose por estrato de personal ocupado. |
| `latitud_centroide`, `longitud_centroide` | `float32` | Centroide geográfico municipal en WGS84 (`EPSG:4326`). |
| `pct_concentracion_estatal` | `float32` | Participación porcentual del municipio respecto a las 119 PYMES del estado. |
| `archivo_origen_bronce`, `fecha_ingesta_bronce_utc`, `sha256_origen_bronce`, `id_linaje` | `str` | Huella criptográfica de linaje hacia `denue/denue_colima_quimicos.json.gz`. |

---

## 4. `exposicion_geo_tecnologica.csv` / `.parquet` (10 filas $\times$ 13 columnas)
Integra la densidad municipal de PYMES (`total_pymes_distribucion`, `pct_distribuidoras_estatal`) con el perfil de exposición cibernética (`cvss_promedio_parque_ti`, `vulnerabilidades_criticas_pico`, `total_explotadas_kev`) para calcular `score_exposicion_combinado` y `nivel_riesgo_geoespacial`, preservando las 4 columnas de linaje a Bronce.

---

## 5. Tablas de Auditoría, Benchmarking y Laboratorio Estadístico
* **`trazabilidad_cve_oro.csv` (2,024 filas):** Mapea cada `cve_id` con su `grupo`, `periodo`, `cvss_base`, `severidad_discreta`, `en_kev`, rutas de archivo NVD/KEV en Bronze, SHA-256 y `id_linaje`.
* **`linaje_registros.csv` (5 filas):** Consolida artefactos Gold, tipo de entidad, total de registros, fuentes Bronze, ventanas temporales y estado `trazabilidad_100_pct`.
* **`metricas_optimizacion.csv` (8 filas):** Registra `dimension`, `metrica`, `antes_baseline`, `despues_optimizado`, `mejora_pct` y `factor_mejora`.
* **Tablas `estadistica_*.csv` y `experimento_*.csv`:** Almacenan los resultados reproducibles de `laboratorio/` para consumo directo del tablero y auditoría.
