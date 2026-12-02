# Relatoría E1 — Datos Limpios, Confiables y Pronóstico

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta:** `e1` | **Fecha:** Noviembre–Diciembre 2026
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`

---

## 1. ¿Qué nos propusimos?

Consolidar los datos crudos de la Capa Bronze (`NIST NVD v2.0` y `CISA KEV`) en una Capa Silver confiable protegida por contratos de calidad declarativos (**Pandera**) y desvío a cuarentena, generar la tabla analítica continua de Capa Gold (`series_mensuales.csv` y `series_modelo.csv`), ejecutar el laboratorio estadístico de series de tiempo para obtener un pronóstico validado, y establecer el **Plan SQA IEEE 730**, métricas de disponibilidad real (`>= 95 %`) y la Puerta de Calidad 2 en CI.

---

## 2. ¿Qué hicimos?

- **Ingeniería de Datos:** Se construyó `src/silver/limpieza.py` y `src/silver/calidad.py`, deduplicando `2,827` entradas en `2,024` CVEs válidos (`803` duplicados removidos) bajo el esquema `EsquemaSilverVulnerabilidades` con cuarentena explícita en `data/cuarentena/cuarentena_silver.csv` (`0` registros defectuosos reales). En `src/gold/series.py` se generó la matriz contigua de `366` filas × `28` columnas (`61` meses de `2021-11` a `2026-11` × `6` familias tecnológicas), con winsorización IQR/MAD, escalado MinMax/Z-Score y discretización de riesgo.
- **Análisis Estadístico:** Se implementó `laboratorio/mod_01_series_tiempo.py` y `laboratorio/01_series_tiempo.ipynb`. Se comparó descomposición aditiva (`err = 11.557`) vs multiplicativa (`11.761`), prueba Dickey-Fuller aumentada (`ADF` orig `p = 1.0`, diff1 `p = 0.4045`), gráficas ACF/PACF, correlación cruzada instantánea (`r = 0.6649`) y competencia entre `SES`, `Holt`, **`Holt-Winters`** (ganador, `RMSE = 98.245, MAE = 68.478`) y `ARIMA(0,1,2)`, validando residuos con Ljung-Box (`p_lag12 = 0.9274`).
- **Calidad en los Sistemas de Información:** Se redactó `docs/calidad/plan-sqa-ieee730.md`, se midió la disponibilidad histórica en GitHub Actions (**`95.04 %`**, `MTBF = 526.38 h`, `MTTR = 27.45 h`), y se reforzó `.github/workflows/extraer.yml` con `ruff`, `coverage >= 60 %`, `pip-audit` y `gitleaks`.

---

## 3. ¿Qué decidimos y por qué?

- **Pandera con cuarentena no destructiva:** En lugar de usar `dropna()` silencioso, los registros que rompen reglas se separan a `data/cuarentena/` conservando auditoría forense de causa y columna.
- **Descomposición aditiva y modelo ganador por error fuera de muestra:** Se eligió el modelo `Holt-Winters` por presentar el menor `RMSE` (`98.245`) y `MAE` (`68.478`) en los últimos 12 meses de validación sin dejar autocorrelación residual (`Ljung-Box p > 0.05`).
- **Normalización estricta de fin de línea (`LF`):** Se adoptó `.gitattributes` y `lineterminator="\n"` para garantizar reproducibilidad binaria entre Windows y Ubuntu.

---

## 4. ¿Qué salió mal y cómo lo corregimos?

- **Fallo en CI por diferencia CRLF/LF y dependencias:** El run remoto `46548198788` falló en Ubuntu porque los CSV escritos en Windows producían hashes SHA-256 distintos a Linux y faltaba `reportlab` en `requirements.txt`. Se corrigió en el commit `058d0e9` mediante `.gitattributes`, escrituras forzadas en LF y actualización de `requirements.txt`.
- **Registros sin puntaje CVSS en NVD:** Se detectaron CVE recientes o antiguos con CVSS nulo, corrigiéndose mediante imputación MAR trazada con su bandera `imputado_cvss`.

---

## 5. ¿Qué aprendimos?

### Ingeniería de Datos
Una puerta de calidad declarativa con cuarentena convierte errores silenciosos de fuentes externas en trazas auditables, mientras que la coherencia de plataforma (`LF`, `UTF-8`, rutas `pathlib`) es indispensable para la reproducibilidad en CI.

### Análisis Estadístico para Ciencia de Datos
Ningún pronóstico es válido solo por tener buen ajuste histórico; validar fuera de muestra (`MAE/RMSE/MAPE`) y exigir ruido blanco en residuos (`Ljung-Box`) como **Puerta de Calidad 3** evita entregar proyecciones sesgadas.

### Calidad en los Sistemas de Información
Medir `MTBF`, `MTTR` y disponibilidad real desde bitácoras de ejecución transforma el aseguramiento de calidad (IEEE 730) en evidencia cuantitativa verificable y no en teoría documental.

---

## 6. Evidencias

- Pipeline Silver y Gold CVE: [src/silver/limpieza.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/silver/limpieza.py), [src/gold/series.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/src/gold/series.py)
- Laboratorio de series de tiempo: [01_series_tiempo.ipynb](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/laboratorio/01_series_tiempo.ipynb) y gráficas en `docs/figuras/01_*.png`
- Plan SQA IEEE 730 y reparación CI: [plan-sqa-ieee730.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/calidad/plan-sqa-ieee730.md)
- Commits verificados: `4a5061d` (tag `e1`), `058d0e9` (CI verde), `e0c6a3e` (laboratorio ejecutado), `39e490c` (SQA IEEE 730)

---

## Uso de IA generativa

Se utilizó asistencia de IA generativa (Antigravity) para acelerar la redacción del esquema Pandera, el diagnóstico del desajuste CRLF/LF en GitHub Actions y la generación de gráficas comparativas de pronóstico. Cada cifra (`2,024` CVEs, `RMSE = 98.245`, `Ljung-Box p = 0.9274`, disponibilidad `95.04 %`) fue verificada directamente ejecutando `unittest`, `coverage` y los scripts en Python sobre los archivos reales del repositorio bajo autoría y revisión individual de Diego Vargas Pérez Arce.
