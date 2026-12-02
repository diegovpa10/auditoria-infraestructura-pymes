# Relatoría E3 — Optimización, Análisis Multivariado y Sello TDL

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta:** `e3` | **Fecha:** Noviembre–Diciembre 2026
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`

---

## 1. ¿Qué nos propusimos?

Medir y demostrar la optimización integral del pipeline (**antes vs. después** en tiempo CPU, RAM, disco en Parquet y lectura I/O), publicar la versión abierta certificada del dataset bajo licencia **`CC-BY-4.0`** con ficha **Datasheet ACM** y **Plan B de contingencia**; ejecutar el análisis multivariado completo (**PCA y MANOVA** sobre `6` variables con verificación de normalidad multivariada); y cerrar la evaluación de madurez (**MoProSoft / CMMI**), retrospectiva **PSP** y candidatura formal al **Sello TDL**.

---

## 2. ¿Qué hicimos?

- **Ingeniería de Datos:** Se implementaron `src/benchmark/benchmark_optimizacion.py` y `src/publish/publicar_dataset.py`. Se vectorizó la discretización Gold (`11.379 ms → 2.870 ms`, **`3.96x`**), se comprimió memoria en Gold (**`-41.28 %`**) y Silver (**`-16.67 %`**), y se adoptó Parquet (`-76.73 %` almacenamiento Silver, `-59.74 %` Gold, lectura **`3.78x`** más rápida; pico total medido con `tracemalloc` de **`15.67 MB`**). Se publicaron los 6 archivos CSV/Parquet más `metadata.json` SHA-256 en `data/public/`, `LICENSE`, `data/gold/diccionario.md`, `docs/E3/datasheet.md` y `docs/E3/plan-b-resiliencia.md`.
- **Análisis Estadístico:** Se ejecutó `laboratorio/mod_03_multivariado.py` y `03_multivariado_pca_manova.ipynb` sobre `N = 366` observaciones y `6` variables (`total_cves`, `cves_criticos`, `cves_altos`, `cvss_promedio`, `cvss_max`, `conteo_kev_catalogo`). Las pruebas **Mardia** y **Henze-Zirkler** rechazaron normalidad multivariada (`p = 0.0`), activando la **Puerta 3** hacia **Traza de Pillai**. En **PCA**, `PC1` (`50.41 %`) y `PC2` (`24.65 %`) acumularon **`75.06 %`** de la varianza (`91.23 %` hasta `PC3`). El **MANOVA** confirmó diferencias altamente significativas por macro-categoría (`Pillai p = 5.86e-19`) y grupo (`p = 4.08e-49`).
- **Calidad en los Sistemas de Información:** Se creó `docs/calidad/cierre-auditoria-madurez-tdl.md` con cierre de los 5 hallazgos internos (`AUD-01..05`, **`0` críticos abiertos**), autoevaluación frente a **MoProSoft** y **CMMI**, tabla comparativa (`ISO 9001`, `MoProSoft`, `ISO/IEC 33000 SPICE`, `CMMI`, `PSP`), retrospectiva PSP (`1,865 min = 31.08 h`, `5` defectos = `45 min`) y matriz de cumplimiento del **Sello TDL**.

---

## 3. ¿Qué decidimos y por qué?

- **Activar Traza de Pillai como criterio robusto en MANOVA:** Al fallar la normalidad multivariada y detectarse valores extremos naturales en oleadas de vulnerabilidades (Mahalanobis), la literatura estadística y la Puerta 3 determinan que Pillai conserva mejor la tasa de error Tipo I en diseños balanceados frente a Wilks o Roy.
- **Publicación dual CSV + Parquet con hashes LF deterministas:** CSV garantiza apertura universal en Excel/web y Parquet optimiza el consumo programático; unificar LF garantiza hashes idénticos entre desarrolladores Windows y servidores Linux.
- **Documentar limitaciones y usos prohibidos explícitamente:** Para evitar que el índice territorial se use de manera punitiva o discriminatoria contra microempresas de Colima.

---

## 4. ¿Qué salió mal y cómo lo corregimos?

- **Discrepancia entre documentos iniciales y métricas finales tras el laboratorio estadístico:** Al ejecutar por primera vez el laboratorio y re-ejecutar el benchmark integral, las métricas pasaron de `2,019` a `2,024` CVEs y de `3.54x` a `3.96x`, por lo que las relatorías y reportes debieron sincronizarse con los archivos vivos de `data/gold/`. Se automatizó la lectura desde JSON/CSV en `generar_reporte_cliente_pdf.py` y `tablero/app.py`.
- **Diferencia de ordenamiento de registros al publicar `data/public/`:** Resuelto fijando `sort_values` determinista y `lineterminator="\n"` en `src/publish/publicar_dataset.py`.

---

## 5. ¿Qué aprendimos?

### Ingeniería de Datos
Una mejora de rendimiento solo es defendible cuando se mide línea por línea (`time.perf_counter`, `tracemalloc`, bytes en disco) y mantiene `paridad_exacta = True` respecto a la línea base sin introducir regresiones.

### Análisis Estadístico para Ciencia de Datos
Cuando múltiples métricas de severidad y volumen covarían, el PCA revela dimensiones latentes interpretables (volumen general frente a explotación activa KEV) y las pruebas de supuestos multivariados evitan conclusiones inválidas por asimetría extrema.

### Calidad en los Sistemas de Información
El **Sello TDL** sintetiza madurez de proceso (`PSP`, `MoProSoft`/`CMMI`), ingeniería disciplinada (`IEEE 730`, CI en verde, `0` secretos) y calidad formal de producto y datos (`ISO/IEC 25010` y `25012`).

---

## 6. Evidencias

- Benchmark y dataset público: [benchmark_optimizacion.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/benchmark/benchmark_optimizacion.py), [publicar_dataset.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/publish/publicar_dataset.py), [diccionario.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/data/gold/diccionario.md), [datasheet.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/E3/datasheet.md)
- Laboratorio multivariado: [03_multivariado_pca_manova.ipynb](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/laboratorio/03_multivariado_pca_manova.ipynb) y `docs/figuras/03_*.png`
- Madurez, PSP y Sello TDL: [cierre-auditoria-madurez-tdl.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/calidad/cierre-auditoria-madurez-tdl.md)
- Commits verificados: `7100e1c` / `24aa1b2` (tag `e3`), `ea1c184`, `e0c6a3e`, `39e490c`

---

## Uso de IA generativa

Se empleó Antigravity para implementar las pruebas multivariadas de Mardia y Henze-Zirkler, redactar las tablas comparativas de modelos de madurez (`MoProSoft`, `CMMI`, `SPICE`) y verificar la trazabilidad del diccionario Capa Oro. Todas las mediciones estadísticas, pesos de archivo, hashes SHA-256 y resultados de `unittest` fueron comprobados directamente tras ejecución local y en GitHub Actions bajo responsabilidad individual de Diego Vargas Pérez Arce.
