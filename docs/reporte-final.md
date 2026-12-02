# Reporte Técnico Final — Observatorio de Ciberseguridad e Infraestructura PYME de Colima

**Autoría Individual:** Diego Vargas Pérez Arce
**Institución:** Tecnológico Nacional de México · Instituto Tecnológico de Colima
**Materias Integradas:** Ingeniería de Datos · Análisis Estadístico para Ciencia de Datos · Calidad en los Sistemas de Información
**Versión / Etiqueta Oficial:** `e4` (Diciembre 2026) · **Licencia Abierta:** `CC-BY-4.0`
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`

---

## 1. Resumen Ejecutivo

Las micro, pequeñas y medianas empresas del sector químico en Colima operan con infraestructura tecnológica cotidiana (`Windows/Office`, cámaras IP/DVR, ruteadores de planta, soporte remoto y software contable) sin contar con equipos dedicados de ciberseguridad. Este observatorio integra fuentes reales no invasivas (**NIST NVD v2.0**, **CISA KEV** e **INEGI DENUE**) bajo una arquitectura **Medallion (`Bronze -> Silver -> Gold -> Public`)**, un laboratorio estadístico completo (`laboratorio/`) y un marco formal de aseguramiento de calidad certificable con el **Sello TDL**.

| Indicador Verificado | Valor Real Medido | Respaldo en Repositorio |
| :--- | :--- | :--- |
| Vulnerabilidades únicas analizadas (`Silver`) | **2,024 CVEs** (`803` duplicados removidos, `0` cuarentena) | `data/silver/vulnerabilidades.parquet` |
| PYMES químicas censadas en Colima (`DENUE`) | **119 unidades** en **10 municipios** (`79.83 %` micro `0–5`) | `data/gold/denue_municipios_colima.csv` |
| Matriz mensual continua (`Gold`) | **366 filas × 28 cols** (`61` meses `2021-11` a `2026-11`) | `data/gold/series_mensuales.csv` |
| Pronóstico ganador (`Holt-Winters`) | **RMSE = 98.245**, **Ljung-Box p(12) = 0.9274**, `283 -> 427` CVEs/mes | `data/gold/estadistica_series_resumen.json` |
| Optimización medida (`E3`) & Factorial (`2³`) | **3.96x** velocidad Gold, **-76.73 %** disco Parquet, **15.67 MB** RAM pico | `data/gold/metricas_optimizacion.csv` |
| Disponibilidad CI (IEEE 730) & Cobertura | **95.04 %** (`MTBF = 526.38 h`, `MTTR = 27.45 h`), **76 %** cob. (**40** pruebas) | `docs/calidad/plan-sqa-ieee730.md` |
| Calidad ISO/IEC 25010 & 25012 + PSP | **9.63 / 10** en 8 características, **100 %** completitud Gold, **31.08 h / 5 defectos** | `docs/calidad/evaluacion-iso-25010-25012.md` |

---

## 2. Arquitectura Medallion e Ingeniería de Datos (E0–E3)

1. **Capa Bronze (`src/bronze/`):** Extracción reproducible desde NIST NVD API v2.0, catálogo CISA KEV y DENUE INEGI con preservación cruda gzip/json/csv y huella SHA-256 (`data/bronze/metadata.csv`).
2. **Capa Silver (`src/silver/`):** Limpieza, deduplicación, validación declarativa con **Pandera** y desvío automático a `data/cuarentena/` (`0` registros desviados en corrida real; puerta probada con casos sintéticos). Eliminación total de razones sociales, teléfonos y correos mediante seudonimización `PYME-DIST-COL-001..119` (`docs/etica-datos.md`), manteniendo coordenadas proyectadas a **UTM Zona 13N (`EPSG:32613`)** con GeoPandas.
3. **Capa Gold (`src/gold/`):** Discretización de riesgo, winsorización IQR/MAD, escalado MinMax/Z-Score, series mensuales contiguas (61 meses × 6 familias tecnológicas), agregación geoespacial municipal (`exposicion_geo_tecnologica.csv`), trazabilidad 100 % de linaje (`linaje_registros.csv`) y diccionario completo (`data/gold/diccionario.md`).
4. **Optimización y Publicación (`src/benchmark/`, `src/publish/`):**
   - Vectorización NumPy en discretización Gold: **11.38 ms → 2.87 ms** (`74.77 %` más rápida, **3.96x**).
   - Formato columnar **Apache Parquet (`snappy`)** vs CSV: **-76.73 %** tamaño en Silver (`4.3x`), **-59.74 %** en Gold (`2.48x`) y **3.78x** lectura más rápida (`64.16 ms → 16.99 ms`).
   - Compresión de memoria RAM (`int32`/`float32`/`category`): **-41.28 %** en Gold (`139.89 → 82.14 KB`) y **-16.67 %** en Silver (`1,480.62 → 1,233.74 KB`), con pico medido por `tracemalloc` de **15.67 MB**.
   - Publicación abierta en `data/public/` bajo **CC-BY-4.0**, catálogo `metadata.json` SHA-256 LF determinista y ficha `docs/E3/datasheet.md`. Plan de contingencia operativa en `docs/E3/plan-b-resiliencia.md`.

---

## 3. Laboratorio Estadístico Completo (`laboratorio/`)

Se implementaron 3 módulos ejecutables (`mod_01_series_tiempo.py`, `mod_02_experimento_factorial.py`, `mod_03_multivariado.py`), 3 notebooks ejecutados (`01` a `03`), 9 gráficas a 300 DPI en `docs/figuras/` y verificación automática de supuestos (**Puerta de Calidad 3**):

### 3.1 Series de Tiempo y Pronóstico (`01_series_tiempo.ipynb`)
- **Descomposición:** Aditiva seleccionada frente a multiplicativa por menor error residual (`11.557` vs `11.761`).
- **Estacionariedad y correlación:** ADF original `stat = 2.9494, p = 1.0`; primera diferencia (`d = 1`) con `stat = -1.7522, p = 0.4045`; correlación cruzada instantánea (`lag 0`) entre volumen total y CVEs críticos `r = 0.6649`.
- **Competencia (12 meses out-of-sample):** **Ganador `Holt_Winters`** (`RMSE = 98.245, MAE = 68.478, MAPE = 63.18 %, AIC = 219.8`), superando a `Holt` (`RMSE = 98.539`), `ARIMA(0,1,2)` (`RMSE = 101.056`) y `SES` (`RMSE = 101.464`).
- **Puerta 3 y Pronóstico 6 meses:** Residuos validados como ruido blanco mediante **Ljung-Box (`p_6 = 0.9505, p_12 = 0.9274`)**. Proyección `2026-12` a `2027-05` desde `283.38` (`IC 95 % [251.74, 315.03]`) hasta `427.26` CVEs/mes (`[349.75, 504.77]`).

### 3.2 Diseño Experimental y Optimización (`02_experimento_factorial.ipynb`)
- **Factorial Completo $2^3$ (24 corridas aleatorizadas en 3 bloques):** Factores `vectorizacion` × `cache_esquemas` × `formato_io`. El factor `formato_io` (`Parquet_Snappy` vs `CSV`) resultó altamente significativo (`F = 115.33, p = 3.84e-8`).
- **ANOVA Dos Vías $3 \times 3$ (18 corridas):** Significancia en formato (`F = 522.99, p = 5e-10`), escala (`F = 566.07, p = 3e-10`) e interacción (`F = 127.42, p = 6.47e-8`).
- **Supuestos y Confirmación:** Homocedasticidad de Levene cumplida (`p = 0.578`), independencia Durbin-Watson (`DW = 1.6047`), corrida de confirmación en combinación óptima (`NumPy_Select + Sin_Cache + Parquet_Snappy`, `n = 5`) de **`228.10 ± 4.99 ms`** (predicho `223.28 ms`), más matriz comparativa del diseño fraccionado $2^{4-1}$ con generador `D = ABC` (**50 % ahorro de corridas**).

### 3.3 Análisis Multivariado PCA y MANOVA (`03_multivariado_pca_manova.ipynb`)
- **Puerta 3 de Normalidad Multivariada ($N = 366, p = 6$ variables):** Mardia (`b1,p = 272.47, p = 0; b2,p = 374.83, p = 0`) y Henze-Zirkler (`HZ = 78.27, p = 0`) rechazan normalidad estricta, por lo que la puerta selecciona automáticamente **Traza de Pillai** (estadístico robusto en diseño balanceado).
- **PCA:** `PC1` (Índice de Volumen y Severidad, `50.41 %`) + `PC2` (Índice de Explotación Activa vs Volumen, `24.65 %`) explican el **`75.06 %`** de la varianza (`91.23 %` con `PC3`).
- **MANOVA:** Diferencias multivariadas altamente significativas tanto por macro-categoría (`Pillai p = 5.86e-19`, `Wilks p = 1.92e-19`) como por los 6 grupos tecnológicos (`Pillai p = 4.08e-49`).

---

## 4. Calidad de Software, Seguridad, PSP y Sello TDL

- **Plan SQA IEEE 730 y Disponibilidad CI (`docs/calidad/plan-sqa-ieee730.md`):** Matriz de requerimientos verificables (`REQ-01` a `REQ-10`). Medición histórica en `.github/workflows/extraer.yml`: **7 corridas** (6 exitosas, 1 falla diagnosticada y resuelta por terminadores CRLF/LF en `46548198788`), **`MTBF = 526.38 h`**, **`MTTR = 27.45 h`**, **Disponibilidad real `A = 95.04 %`** (`>= 95 %` requerido).
- **Puerta de Calidad 2 en CI:** Linter **`ruff`** (`0` errores), cobertura **`coverage >= 60 %`** (**76 %** medido sobre `40` pruebas unitarias), **`pip-audit`** sin vulnerabilidades críticas y verificación de secretos **`gitleaks`** (`0` secretos).
- **ISO/IEC 25010 & 25012 (`docs/calidad/evaluacion-iso-25010-25012.md`):** Evaluación medida promedio **`9.63 / 10`** en las 8 características del producto y **`100.0 %`** de completitud en tablas analíticas de Capa Oro, junto con cuadro evolutivo `ISO 9126 -> ISO/IEC 25000 SQuaRE` y relación con `ISO 9001`.
- **Madurez, Auditoría Interna y PSP (`docs/calidad/cierre-auditoria-madurez-tdl.md`):** Al ser **trabajo individual sin intercambio externo**, se ejecutó auditoría interna formal (`AUD-01` a `AUD-05`, **`0` hallazgos críticos abiertos**). Autoevaluación contra **MoProSoft** y **CMMI**, registro PSP en `calidad/tiempo-diego.csv` (**1,865 min = 31.08 h** en 20 sesiones) y `calidad/defectos-diego.csv` (**5 defectos** resueltos en 45 min total, 9.0 min promedio). Solicitud formal de certificación **Sello TDL** completada.

---

## 5. Productos Públicos, Modelo de Negocio y Reproducción (E4)

1. **Tablero Público Interactivo en Línea:** [`https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/`](https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/) (`tablero/app.py`, 5 pestañas con demo en vivo de Puerta Pandera, Sello TDL, pronóstico, experimento factorial, mapa DENUE Colima, PCA/MANOVA y descargas `CC-BY-4.0`).
2. **Reporte Ejecutivo para Cliente (2 páginas):** `docs/reporte-inteligencia-cliente.pdf` en lenguaje gerencial no técnico.
3. **Reporte Técnico PDF:** `docs/reporte-final.pdf` compilado mediante `src/publish/generar_reporte_pdf.py`.
4. **Relatoría y Guion de Portafolio:** `docs/relatoria-final-E4.md` y `docs/E4/guion-video.md`.

### Modelo Económico Defendible (Precios y Costos en MXN)
- **Precios propuestos:** Membresía anual para cámaras industriales (`CANACINTRA`/`COPARMEX`) **`$3,500 MXN/mes`** (`$38,000 MXN/año`), auditoría sectorial ISPs **`$6,000 MXN/mes`**, suscripción actuarial ciberseguros **`$8,500 MXN/mes`**, y paquete PYME individual **`$350 MXN/mes`** (manteniendo tablero base y datos `CC-BY-4.0` abiertos en `$0 MXN`).
- **Costos de operación mensuales:** Infraestructura `serverless` en GitHub Actions + Streamlit Cloud = **`$0 MXN/mes`** (`$320 MXN/mes` en VPS privado opcional) + curación y soporte (`~2 h/mes`) = **`$1,200 MXN/mes`**. Costo operativo total **`$1,520 MXN/mes`**; **punto de equilibrio: `1` cliente institucional** o `5` PYMES directas.
