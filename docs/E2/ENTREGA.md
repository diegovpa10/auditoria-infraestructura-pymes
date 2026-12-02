# Entrega E2 — Geoespacial, Experimento Factorial y Auditoría Inicial

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual; sin intercambio externo de repositorio)*
**Etiqueta / Tag oficial:** `e2`
**Relatoría de etapa:** [docs/relatoria-E2.md](../relatoria-E2.md)

---

## 1. Ingeniería de Datos (Fuente DENUE, Linaje y Ética)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Pipeline geoespacial DENUE INEGI | `src/bronze/denue.py`, `src/silver/geo.py`, `src/gold/geo.py` | `119` PYMES químicas en `10` municipios de Colima (`79.83 %` microempresas `0–5`) |
| Proyección métrica y mapa regional | `data/silver/denue_colima_geo.parquet`, `docs/E2/mapa_distribucion.html` | Proyección UTM Zona 13N (`EPSG:32613`) y mapa interactivo Leaflet |
| Cero Datos Personales y auditoría `robots.txt` | `docs/etica-datos.md`, `src/gold/linaje.py` | Seudónimos `PYME-DIST-COL-001..119`; `0` PII; cumplimiento legal LFPDPPP |
| Linaje 100 % y cuarentena geoespacial | `data/gold/linaje_registros.csv`, `data/gold/trazabilidad_cve_oro.csv` | `100 %` de registros Gold enlazados con SHA-256 de archivos Bronze (`0` cuarentena DENUE) |

---

## 2. Análisis Estadístico para Ciencia de Datos (Diseño Experimental $2^3$ y ANOVA)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Notebook y módulo de diseño factorial | `laboratorio/02_experimento_factorial.ipynb`, `laboratorio/mod_02_experimento_factorial.py` | Ejecutado sobre copia temporal aislada de benchmark sin tocar datos productivos |
| Diseño factorial $2^3$ (24 corridas, 3 bloques) | `data/gold/experimento_2k_corridas.csv`, `estadistica_experimento_resumen.json` | Factor `formato_io` (`Parquet_Snappy`) dominante (`F = 115.33, p = 3.84e-8`) |
| ANOVA dos vías $3 \times 3$ y fraccionado $2^{4-1}$ | `data/gold/experimento_anova_resumen.csv`, `experimento_diseno_fraccionado.csv` | Interacción significativa (`F = 127.42, p = 6.47e-8`); fraccionado `D=ABC` ahorra `50 %` |
| Supuestos y corrida de confirmación | `docs/figuras/02_efectos_interaccion.png`, `02_residuos_anova.png` | Levene `p = 0.578`, Durbin-Watson `1.6047`; confirmación óptima `228.10 ± 4.99 ms` |

---

## 3. Calidad en los Sistemas de Información (ISO/IEC 25010, ISO/IEC 25012, PSP y Auditoría)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Evaluación ISO/IEC 25010 e ISO/IEC 25012 | `docs/calidad/evaluacion-iso-25010-25012.md` | Promedio **`9.63 / 10`** (8 características software) y **`100 %`** completitud Gold (`ISO 25012`) |
| Cuadro comparativo ISO 9126 / SQuaRE / ISO 9001 | `docs/calidad/evaluacion-iso-25010-25012.md` | Trazabilidad completa entre calidad de proceso y producto |
| Registro individual PSP (tiempo y defectos) | `calidad/tiempo-diego.csv`, `calidad/defectos-diego.csv` | Registro detallado por fases (`31.08 h` acumuladas, `5` defectos corregidos) |
| Auditoría interna formal (trabajo individual) | `docs/calidad/cierre-auditoria-madurez-tdl.md` | Hallazgos `AUD-01..05` documentados y cerrados (`0` críticos abiertos) |

---

## 4. Issues, Hallazgos y Estado de Pruebas

- **Pruebas unitarias vigentes en el repositorio:** **39 pruebas** (`unittest`, incluyendo pruebas geoespaciales, linaje, contratos Pandera, laboratorio y tablero; cobertura `76 %`).
- **Hallazgo de auditoría interna resuelto (`AUD-02` / `AUD-03`):** Validación explícita del uso exclusivo de proyecto individual (sin intercambio externo en el grupo) y homogeneización de métricas estadísticas en reportes.
