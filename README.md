# Observatorio de Ciberseguridad e Infraestructura PYME de Colima

[![CI Pipeline & Calidad](https://github.com/diegovpa10/auditoria-infraestructura-pymes/actions/workflows/extraer.yml/badge.svg)](https://github.com/diegovpa10/auditoria-infraestructura-pymes/actions/workflows/extraer.yml)
![Licencia CC BY 4.0](https://img.shields.io/badge/Licencia-CC%20BY%204.0-blue.svg)
![Sello TDL](https://img.shields.io/badge/Sello%20TDL-Verificado%20(95.04%25%20Disp.)-brightgreen.svg)

Observatorio reproducible e interdisciplinario (**Ingeniería de Datos**, **Análisis Estadístico para Ciencia de Datos** y **Calidad en los Sistemas de Información**) construido como **trabajo individual** por **Diego Vargas Pérez Arce** (TecNM · Instituto Tecnológico de Colima).

Monitorea no invasivamente la superficie de exposición tecnológica de las **119 PYMES químicas de Colima** (`INEGI DENUE`) cruzada contra **2,024 vulnerabilidades reales (`NIST NVD v2.0` y `CISA KEV`)**, con certificación **Sello TDL**, tablero interactivo público en **Streamlit** y datasets abiertos bajo licencia **CC-BY-4.0**.

---

## Tablero Público en Streamlit (En Línea y Despliegue Local)

- **URL Pública Activa (Streamlit Community Cloud):** **[https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/](https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/)**

### Ejecución local
```bash
pip install -r requirements.txt
streamlit run tablero/app.py
```

### Despliegue en Streamlit Community Cloud
1. Ingresa a [share.streamlit.io](https://share.streamlit.io/) e inicia sesión con tu cuenta de GitHub.
2. Selecciona **Create app** → **Deploy a public app from GitHub**.
3. Configura los parámetros exactos:
   - **Repository:** `diegovpa10/auditoria-infraestructura-pymes`
   - **Branch:** `main`
   - **Main file path:** `tablero/app.py`
4. Haz clic en **Deploy!** El archivo [`requirements.txt`](requirements.txt) y la configuración en [`.streamlit/config.toml`](.streamlit/config.toml) preparan automáticamente el entorno sobre los datos curados en `data/gold/` y `data/public/`.

---

## Arquitectura Medallion y Laboratorio de Datos

- **Capa Bronze (`src/bronze/`, `data/bronze/`):** Extracción reproducible desde **NIST NVD v2.0**, **CISA KEV** e **INEGI DENUE** con sellos temporales UTC y huella **SHA-256**.
- **Capa Silver (`src/silver/`, `data/silver/`, `data/cuarentena/`):** Limpieza, deduplicación (`803` duplicados removidos), contratos **Pandera** con cuarentena no destructiva (`0` defectuosos en corrida real), **Cero Datos Personales** (seudonimización `PYME-DIST-COL-001..119`) y proyección **UTM Zona 13N (`EPSG:32613`)**.
- **Capa Gold (`src/gold/`, `data/gold/`):** Matriz continua de `366` filas × `28` columnas (`61` meses `2021-11` a `2026-11`), winsorización IQR/MAD, escalado MinMax/Z-Score, linaje al `100 %`, diccionario técnico ([`data/gold/diccionario.md`](data/gold/diccionario.md)) y mapa geoespacial DENUE.
- **Publicación Abierta (`data/public/`):** 6 archivos duales `CSV` + `Apache Parquet` con catálogo `metadata.json` SHA-256 en formato `LF` bajo [`LICENSE`](LICENSE) (`CC-BY-4.0`) y [`docs/E3/datasheet.md`](docs/E3/datasheet.md).
- **Laboratorio Estadístico (`laboratorio/`):**
  - [`01_series_tiempo.ipynb`](laboratorio/01_series_tiempo.ipynb): Ganador **Holt-Winters** (`RMSE = 98.245, Ljung-Box p(12) = 0.9274`), pronóstico 6 meses `283 → 427` CVEs/mes.
  - [`02_experimento_factorial.ipynb`](laboratorio/02_experimento_factorial.ipynb): Factorial completo $2^3$ (`24` corridas, `F = 115.33` en Parquet Snappy), ANOVA $3 \times 3$ (`18` corridas), fraccionado $2^{4-1}$ (`50 %` ahorro) y confirmación (`228.10 ± 4.99 ms`).
  - [`03_multivariado_pca_manova.ipynb`](laboratorio/03_multivariado_pca_manova.ipynb): Mardia/Henze-Zirkler → **Traza de Pillai robusta**, PCA (`PC1 + PC2 = 75.06 %`) y MANOVA (`Pillai p = 5.86e-19`).

---

## Indicadores Verificados de Calidad y Optimización

| Dimensión | Evidencia Medida | Documento / Respaldo |
| :--- | :--- | :--- |
| **Optimización CPU / Disco / RAM** | Discretización Gold **3.96x** (`11.38 → 2.87 ms`), Parquet **-76.73 %** disco, RAM Gold **-41.28 %**, pico **15.67 MB** | [`data/gold/metricas_optimizacion.csv`](data/gold/metricas_optimizacion.csv) |
| **Disponibilidad CI (IEEE 730)** | **95.04 %** real (`7` corridas GH Actions, `MTBF = 526.38 h`, `MTTR = 27.45 h`) | [`docs/calidad/plan-sqa-ieee730.md`](docs/calidad/plan-sqa-ieee730.md) |
| **Puerta de Calidad 2 en CI** | **40** pruebas `unittest`, **76 %** cobertura (`>= 60 %`), `ruff` (`0` errores), `pip-audit`, `gitleaks` (`0` secretos) | [`.github/workflows/extraer.yml`](.github/workflows/extraer.yml) |
| **ISO/IEC 25010 & 25012 + PSP** | **9.63 / 10** en calidad software, **100 %** completitud Gold, **31.08 h** / **5 defectos** PSP, **0** críticos abiertos | [`docs/calidad/evaluacion-iso-25010-25012.md`](docs/calidad/evaluacion-iso-25010-25012.md), [`docs/calidad/cierre-auditoria-madurez-tdl.md`](docs/calidad/cierre-auditoria-madurez-tdl.md) |

---

## Entregables y Navegación Principal

- **Reporte Ejecutivo Cliente (2 páginas):** [`docs/reporte-inteligencia-cliente.pdf`](docs/reporte-inteligencia-cliente.pdf)
- **Reporte Técnico Final:** [`docs/reporte-final.pdf`](docs/reporte-final.pdf) | [`docs/reporte-final.md`](docs/reporte-final.md)
- **Guion de Video (2 min) y Demo Day:** [`docs/E4/guion-video.md`](docs/E4/guion-video.md) | [`docs/E4/PITCH.md`](docs/E4/PITCH.md) | [`docs/E4/demo-en-vivo.md`](docs/E4/demo-en-vivo.md) | [`docs/E4/diapositivas.html`](docs/E4/diapositivas.html)
- **Entregas y Relatorías (`E1`–`E4`):** [`docs/E1/ENTREGA.md`](docs/E1/ENTREGA.md) · [`docs/E2/ENTREGA.md`](docs/E2/ENTREGA.md) · [`docs/E3/ENTREGA.md`](docs/E3/ENTREGA.md) · [`docs/E4/ENTREGA.md`](docs/E4/ENTREGA.md) · [`docs/relatoria-final-E4.md`](docs/relatoria-final-E4.md)
- **Plan de Contingencia Demo Day:** [`docs/E3/plan-b-resiliencia.md`](docs/E3/plan-b-resiliencia.md)

---

## Reproducibilidad Local Rápida

```bash
git clone https://github.com/diegovpa10/auditoria-infraestructura-pymes.git
cd auditoria-infraestructura-pymes
pip install -r requirements.txt -r requirements-dev.txt
python -m ruff check src tests laboratorio tablero
python -m coverage run -m unittest discover -s tests
python -m coverage report --fail-under=60
```
