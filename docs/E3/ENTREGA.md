# Entrega E3 — Optimización, Dataset Publicado, Multivariado y Sello TDL

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta / Tag oficial:** `e3`
**Relatoría de etapa:** [docs/relatoria-E3.md](../relatoria-E3.md)

---

## 1. Ingeniería de Datos (Optimización Medida, Publicación Abierta y Plan B)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Benchmark cuantitativo antes vs. después | `src/benchmark/benchmark_optimizacion.py`, `data/gold/metricas_optimizacion.csv` | CPU Gold **`3.96x`** (`11.38 → 2.87 ms`), RAM Gold `-41.28 %`, Disco Silver **`-76.73 %`**, pico **`15.67 MB`** |
| Dataset público certificado (CSV + Parquet) | `src/publish/publicar_dataset.py`, `data/public/`, `LICENSE` | `6` archivos de datos + `metadata.json` SHA-256 LF bajo licencia abierta **`CC-BY-4.0`** |
| Ficha técnica Datasheet y Plan de Resiliencia | `docs/E3/datasheet.md`, `docs/E3/plan-b-resiliencia.md` | Estructura completa ACM (Gebru et al.) con limitaciones, usos prohibidos y Plan B Demo Day |

---

## 2. Análisis Estadístico para Ciencia de Datos (Multivariado: PCA y MANOVA)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Notebook y módulo multivariado (`N = 366, p = 6`) | `laboratorio/03_multivariado_pca_manova.ipynb`, `laboratorio/mod_03_multivariado.py` | Ejecutado sobre `total_cves`, `cves_criticos`, `cves_altos`, `cvss_promedio`, `cvss_max`, `conteo_kev_catalogo` |
| Supuestos de normalidad multivariada (Puerta 3) | `data/gold/estadistica_multivariado_resumen.json`, `03_mahalanobis_qq.png` | Mardia (`p = 0.0`) y Henze-Zirkler (`HZ = 78.27, p = 0.0`) rechazan normalidad → activa **Traza de Pillai** |
| Análisis de Componentes Principales (PCA) | `estadistica_pca_cargas.csv`, `estadistica_pca_proyeccion.csv`, `03_pca_sedimentacion_biplot.png` | **`PC1` (50.41 %) + `PC2` (24.65 %) = `75.06 %`** varianza explicada (`91.23 %` hasta `PC3`) |
| MANOVA (Traza de Pillai y Lambda de Wilks) | `data/gold/estadistica_manova.csv` | Diferencias altamente significativas: macro-categorías **`Pillai p = 5.86e-19`**, grupos **`p = 4.08e-49`** |

---

## 3. Calidad en los Sistemas de Información (Madurez MoProSoft/CMMI, PSP y Sello TDL)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Cierre de auditoría interna (`AUD-01`..`AUD-05`) | `docs/calidad/cierre-auditoria-madurez-tdl.md` | **0 hallazgos críticos abiertos** (auditoría interna documentada al ser trabajo individual) |
| Autoevaluación de madurez y comparativa | `docs/calidad/cierre-auditoria-madurez-tdl.md` | Evaluación contra **MoProSoft** y **CMMI** + tabla ISO 9001 / MoProSoft / SPICE 33000 / CMMI / PSP |
| Retrospectiva PSP completa | `calidad/tiempo-diego.csv`, `calidad/defectos-diego.csv` | **1,865 min (`31.08 h`)** medidas en 20 sesiones; **5 defectos** corregidos (`45 min`, `9.0 min` prom.) |
| Solicitud y cumplimiento integral **Sello TDL** | `docs/calidad/cierre-auditoria-madurez-tdl.md` | Cumple los 6 criterios: Disp. `95.04 %`, Oro `100 %`, Cob. `76 %`, `0` secretos, `0` críticos, reproducible |

---

## 4. Issues, Hallazgos y Verificación de Suite

- **AUD-01..AUD-05 (Cerrados):** Corrección de hashes CRLF/LF en `data/public/`, incorporación de `reportlab`, integración de `laboratorio/` y sincronización del diccionario de Capa Oro (`data/gold/diccionario.md`).
- **Suite verificada:** **`39` pruebas unitarias aprobadas** (`unittest`), `ruff` sin advertencias y cobertura **`76 %`** (`>= 60 %`).
