# Relatoría E2 — Geoespacial, Experimentación y Auditoría Inicial

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta:** `e2` | **Fecha:** Noviembre–Diciembre 2026
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`

---

## 1. ¿Qué nos propusimos?

Integrar una fuente especializada geoespacial oficial (**INEGI DENUE** para el sector químico en Colima) garantizando **Cero Datos Personales** y linaje al `100 %`; demostrar estadísticamente mediante un **experimento factorial $2^3$ y ANOVA $3 \times 3$** qué decisiones de ingeniería optimizan el rendimiento del pipeline; y documentar la evaluación contra **ISO/IEC 25010**, **ISO/IEC 25012**, **PSP** y auditoría de calidad.

---

## 2. ¿Qué hicimos?

- **Ingeniería de Datos:** Se incorporaron `src/bronze/denue.py`, `src/silver/geo.py` y `src/gold/geo.py`, procesando las `119` unidades económicas químicas de Colima en `10` municipios (`79.83 %` microempresas de `0–5` empleados), anonimizadas con IDs deterministas `PYME-DIST-COL-001` a `119`, proyectadas a **UTM Zona 13N (`EPSG:32613`)** y cruzadas con el mapa interactivo `docs/E2/mapa_distribucion.html`. Se construyó `linaje_registros.csv` y `trazabilidad_cve_oro.csv` con `100 %` de rastreabilidad hacia archivos Bronze y SHA-256. Además se documentó `docs/etica-datos.md` y la auditoría empírica de `robots.txt`.
- **Análisis Estadístico:** Se desarrolló `laboratorio/mod_02_experimento_factorial.py` y `laboratorio/02_experimento_factorial.ipynb` sobre copia local de benchmark: diseño factorial $2^3$ aleatorizado (`24` corridas en `3` bloques: `vectorizacion` × `cache_esquemas` × `formato_io`), ANOVA de dos vías $3 \times 3$ con interacción (`18` corridas), diseño fraccionado $2^{4-1}$ (`D = ABC`, `50 %` de ahorro) y verificación de supuestos (Levene `p = 0.578`, Durbin-Watson `1.6047`) con corrida de confirmación óptima (`228.10 ± 4.99 ms`).
- **Calidad en los Sistemas de Información:** Se elaboró `docs/calidad/evaluacion-iso-25010-25012.md` midiendo las 8 características de ISO/IEC 25010 (`9.63 / 10` promedio), completitud ISO/IEC 25012 en Capa Oro (`100 %`), equivalencia `ISO 9126 -> SQuaRE -> ISO 9001`, registro individual PSP (`calidad/tiempo-diego.csv` y `defectos-diego.csv`) y auditoría interna formal (`AUD-01..AUD-05`, al tratarse de proyecto individual sin intercambio entre equipos).

---

## 3. ¿Qué decidimos y por qué?

- **Seudonimización estricta previa a Silver y Gold:** Se eliminaron razones sociales, correos y teléfonos antes de escribir Capa Silver en apego a la LFPDPPP y ética de datos, conservando únicamente coordenadas y tamaño de establecimiento para diagnóstico sectorial sin señalar negocios individuales.
- **Formato columnar Apache Parquet (`snappy`) como estándar analítico:** Decisión respaldada empíricamente por el ANOVA factorial ($2^3$: `F = 115.33, p = 3.84e-8`), no por intuición.
- **Ejecución experimental sobre copia temporal aislada:** Para medir I/O sin contaminar ni alterar `data/gold/` productivo.

---

## 4. ¿Qué salió mal y cómo lo corregimos?

- **Normalidad estricta de residuos en tiempos de I/O (`Shapiro p = 0.0009`):** Debido a colas ligeras de sistema operativo, la distribución exacta de latencias en milisegundos no fue perfectamente gaussiana; se validó homocedasticidad (`Levene p = 0.578`), independencia temporal (`DW = 1.6047`) y se documentó la verificación complementaria sobre `log_tiempo` y tamaño de efecto robusto (`F = 115.33` masivo).
- **Sin intercambio externo de repositorio en clase:** Dado que el desarrollo se realizó de manera **100 % individual**, no hubo repositorio par de otro equipo. Para no dejar vacío el control, se formalizó una auto-auditoría técnica reproducible basada en ISO/IEC 25010/25012 y CI (`AUD-01` a `AUD-05`), documentada con transparencia en `docs/calidad/cierre-auditoria-madurez-tdl.md`.

---

## 5. ¿Qué aprendimos?

### Ingeniería de Datos
Integrar datos geoespaciales exige controlar el sistema de referencia de coordenadas (`EPSG:4326` vs `EPSG:32613` en metros) y garantizar el anonimato y linaje desde el momento mismo de la transformación en Silver.

### Análisis Estadístico para Ciencia de Datos
La aleatorización, el bloqueo y el ANOVA factorial permiten aislar con precisión qué componente técnico genera realmente ganancia de desempeño y cuánto ahorra un diseño fraccionado $2^{k-1}$ cuando los recursos son limitados.

### Calidad en los Sistemas de Información
La calidad de un producto analítico abarca tanto el software (`ISO/IEC 25010`) como los datos mismos (`ISO/IEC 25012`), junto con la disciplina personal de registrar tiempos y defectos (`PSP`) para detectar cuellos de botella tempranos.

---

## 6. Evidencias

- Pipeline geoespacial y mapa: [src/silver/geo.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/silver/geo.py), [src/gold/geo.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/gold/geo.py), [mapa_distribucion.html](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/E2/mapa_distribucion.html)
- Experimento factorial: [02_experimento_factorial.ipynb](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/laboratorio/02_experimento_factorial.ipynb) y `docs/figuras/02_*.png`
- Evaluación ISO 25010/25012 y PSP: [evaluacion-iso-25010-25012.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/calidad/evaluacion-iso-25010-25012.md), [tiempo-diego.csv](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/calidad/tiempo-diego.csv)
- Commits verificados: `96efcdc` (tag `e2`), `e0c6a3e` (experimento), `39e490c` (ISO 25010/25012)

---

## Uso de IA generativa

Se empleó Antigravity para estructurar las pruebas de diseño experimental en Python (`statsmodels`), redactar la matriz de normas ISO y generar el mapa Leaflet. El diseño factorial fue ejecutado localmente sobre el equipo real del proyecto y sus salidas fueron contrastadas contra los JSON/CSV en `data/gold/` y verificadas por `unittest` bajo supervisión de Diego Vargas Pérez Arce.
