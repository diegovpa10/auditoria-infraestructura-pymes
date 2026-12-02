# Evaluación de Calidad del Producto (ISO/IEC 25010) y de los Datos (ISO/IEC 25012)

**Proyecto:** Observatorio de Exposición Digital y Ciberseguridad de PYMES (Colima)  
**Modalidad:** Trabajo Individual — **Responsable:** Diego Vargas Pérez Arce  
**Referencias:** ISO/IEC 25010 (SQuaRE - Product Quality), ISO/IEC 25012 (Data Quality), ISO/IEC 9126, ISO 9001  

---

## 1. Antecedentes Normativos: ISO 9001, ISO/IEC 9126 y Familia ISO/IEC 25000 (SQuaRE)

| Norma | Alcance y Enfoque | Relación con SQuaRE (ISO/IEC 25000) | Aplicación Concreta en el Observatorio |
| :--- | :--- | :--- | :--- |
| **ISO 9001:2015** | Sistema de Gestión de la Calidad con **enfoque basado en procesos** y ciclo PHVA (Planificar-Hacer-Verificar-Actuar). | Aporta el marco organizacional de control documental, mejora continua y atención a no conformidades sobre el que operan 25010 y 25012. | Ciclo iterativo E0 $\rightarrow$ E4, cierre de hallazgos en Git, control de bitácoras PSP y mejora medible en E3. |
| **ISO/IEC 9126 (1991–2001)** | Primer estándar de calidad de producto de software (6 características: Funcionalidad, Fiabilidad, Usabilidad, Eficiencia, Mantenibilidad, Portabilidad). | Fue **sustituida y ampliada** por la familia ISO/IEC 25000 (SQuaRE) para separar seguridad, compatibilidad y calidad intrínseca de datos. | Su estructura histórica sirve de base para medir eficiencia y mantenibilidad modular en `src/`. |
| **ISO/IEC 25010 (SQuaRE)** | Modelo vigente de calidad del producto software compuesto por **8 características** (incorpora **Seguridad** y **Compatibilidad** como ejes independientes). | Sucesora directa de ISO/IEC 9126-1 dentro de la serie SQuaRE (`2500n`–`2504n`). | Evaluación integral de código, extractores, puertas Pandera, CI/CD y laboratorio (Sección 2). |
| **ISO/IEC 25012 (SQuaRE)** | Modelo estándar de **calidad de datos** mediante 15 características inherentes y dependientes del sistema. | Complementa a ISO/IEC 25010 cubriendo aquello que 9126 ignoraba: completitud, exactitud, credibilidad y trazabilidad del dato. | Auditoría cuantitativa directa sobre las tablas de la Capa Oro (`data/gold/`) y `data/public/` (Sección 3). |

---

## 2. Evaluación del Producto Software con ISO/IEC 25010

Cada característica se evaluó con métrica objetiva, instrumento verificable y resultado empírico medido en la última corrida (`2026-12-01` / `02`):

| # | Característica ISO/IEC 25010 | Subcaracterísticas Clave | Métrica Medida | Valor Obtenido | Evidencia | Calif. (0–10) |
| :-: | :--- | :--- | :--- | :---: | :--- | :---: |
| **1** | **Adecuación Funcional** | Completitud, corrección y pertinencia funcional | Requerimientos verificables cumplidos (`REQ-01`..`REQ-06`) y cobertura de módulos Medallion + Estadística | **6/6 (100 %)**; 36 pruebas OK | `docs/calidad/plan-sqa-ieee730.md`, `tests/` | **9.8** |
| **2** | **Eficiencia de Desempeño** | Comportamiento temporal y utilización de recursos | Experimento factorial $2^3$ y $3\times 3$ (`Parquet` vs `CSV`, $F=133.21, p=1.54\times 10^{-8}$) + `benchmark_optimizacion.py` | **3.96x** en vectorización Gold; pico RAM **15.67 MB**; disco **-76.73 %** | `laboratorio/02_experimento_factorial.ipynb`, `metricas_optimizacion.csv` | **9.7** |
| **3** | **Compatibilidad** | Interoperabilidad y coexistencia | Dualidad de formatos estándar sin bloqueo propietario + normalización LF multiplataforma | CSV UTF-8 (LF) + Parquet Snappy + GeoJSON/WGS84 & UTM13N | `.gitattributes`, `data/public/metadata.json` | **9.6** |
| **4** | **Capacidad de Interacción (Usabilidad)** | Inteligibilidad y operabilidad | Tiempo para reproducir y consultar mapas/reportes por terceros sin conocimientos internos | Instructivo 3 pasos + mapa interactivo Leaflet + tablero Streamlit | `README.md`, `docs/E2/mapa_distribucion.html`, `tablero/` | **9.3** |
| **5** | **Fiabilidad** | Madurez, disponibilidad y tolerancia a fallos | Disponibilidad real $A = \text{MTBF}/(\text{MTBF}+\text{MTTR})$ de bitácoras GitHub Actions + reintentos exponenciales 429/5xx | **$A = 95.04\%$** ($\text{MTBF}=526.38\text{h}$); tasa de excepciones no atrapadas **0.0 %** | `plan-sqa-ieee730.md`, `src/bronze/nvd.py` | **9.5** |
| **6** | **Seguridad** | Confidencialidad, integridad y trazabilidad | Secretos expuestos (`Gitleaks` + `test_seguridad.py`), PII en dataset publicado y hashes SHA-256 | **0 secretos**, **0 columnas PII**, **100 % SHA-256 verificado** | GitHub Actions `46810356746`, `docs/etica-datos.md` | **9.9** |
| **7** | **Mantenibilidad** | Modularidad, reusabilidad, capacidad de prueba | Cobertura automática (`coverage`), linter `ruff` sin errores y desacoplamiento por capas (`bronze/silver/gold/publish/laboratorio`) | Cobertura **74 %** ($\ge 60\%$); Ruff **0 errores**; 36 tests unitarios | `pyproject.toml`, `tests/` | **9.5** |
| **8** | **Portabilidad** | Adaptabilidad e instalabilidad | Reproducibilidad verificada en Windows 11 (Python 3.14) y Ubuntu Linux (Python 3.12 en CI) | **100 % reproducible** tras `git clone` + `pip install` | `.github/workflows/extraer.yml` | **9.7** |

**Promedio Global ISO/IEC 25010:** **9.63 / 10.0**

---

## 3. Evaluación de Calidad de los Datos con ISO/IEC 25012 (Capa Oro)

Medida directamente sobre los archivos CSV y Parquet en `data/gold/` y `data/public/` mediante ejecución en Python (`2026-12-01`):

| Característica ISO/IEC 25012 | Clasificación | Métrica Aplicada sobre Capa Oro | Resultado Medido Real | Cumplimiento |
| :--- | :--- | :--- | :--- | :---: |
| **Completitud** | Inherente / Sistema | Porcentaje de celdas válidas no nulas en tablas analíticas principales (`series_mensuales`, `series_modelo`, `denue_municipios_colima`, `exposicion_geo_tecnologica`, `linaje_registros`) | **100.00 %** ($0$ nulos en $366 \times 28$, $366 \times 16$, $10 \times 13$); $78.77\%$ en `trazabilidad_cve_oro` solo por campos KEV legítimamente ausentes en no-KEV ($\ge 95\%$ cumplido) | **Aprobado (100 %)** |
| **Exactitud** | Inherente | Validación de rangos CVSS $[0, 10]$, coordenadas Colima (`lat` $\in [18.5, 19.6]$, `lon` $\in [-104.5, -103.4]$) y distancias métricas UTM 13N | **100 % válido**: 0 registros en cuarentena (`cuarentena_silver.csv` y `cuarentena_denue.csv` vacías en datos reales; bloqueo validado con inyección sintética) | **Aprobado** |
| **Consistencia** | Inherente | Unicidad `(grupo, periodo)` (366/366), malla continua de 61 meses sin huecos, paridad algorítmica `np.select` vs `apply` | **100 % paridad** verificada en `tests/test_optimizacion_dataset.py`; 42 duplicados por keyword removidos en Silver | **Aprobado** |
| **Credibilidad** | Inherente | Procedencia verificable de fuentes gubernamentales primarias + linaje criptográfico SHA-256 hasta Capa Bronce | **100 % de registros con `id_linaje`** y archivo fuente (`trazabilidad_cve_oro.csv`, `2,024` CVEs rastreados) | **Aprobado** |
| **Actualidad** | Inherente | Ventana cubierta y refresco semanal automatizado vía Cron | Cobertura **2021-11 a 2026-11** (61 periodos continuos, meta $\ge 36$) con refresco cada lunes 12:00 UTC | **Aprobado** |
| **Accesibilidad** | Dependiente Sistema | Disponibilidad de formatos abiertos, diccionario y licencia sin restricciones privativas | CSV + Parquet Snappy + `data/gold/diccionario.md` + `docs/E3/datasheet.md` + licencia **CC BY 4.0** | **Aprobado** |
| **Trazabilidad y Confidencialidad** | Dependiente Sistema | Ausencia de PII (LFPDPPP) y registro forense de transformaciones | Seudónimos `PYME-DIST-COL-001..119`; 0 PII; imputación MAR marcada con bandera booleana `cvss_imputado` | **Aprobado** |
