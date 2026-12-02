# Entrega E1 — Datos de Confianza y Pronóstico

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta / Tag oficial:** `e1`
**Relatoría de etapa:** [docs/relatoria-E1.md](../relatoria-E1.md)

---

## 1. Ingeniería de Datos (Capa Plata, Oro y Puerta de Calidad 1)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Script de limpieza y contrato Pandera | `src/silver/limpieza.py`, `src/silver/calidad.py` | Validado (`2,024` CVEs válidos, `803` duplicados removidos) |
| Cuarentena explícita (sin borrado silencioso) | `data/cuarentena/cuarentena_silver.csv` | `0` registros desviados en corrida real; rechazo verificado en pruebas |
| Tabla continua Capa Oro (61 meses × 6 grupos) | `data/gold/series_mensuales.csv`, `src/gold/series.py` | `366` filas × `28` columnas (winsorización IQR/MAD, MinMax, Z-Score) |
| Diccionario de datos Plata / Oro | `data/silver/diccionario.md`, `data/gold/diccionario.md` | Completo (tipos, rangos, reglas Pandera y escalado) |

---

## 2. Análisis Estadístico para Ciencia de Datos (Series de Tiempo)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Notebook y módulo de series de tiempo | `laboratorio/01_series_tiempo.ipynb`, `laboratorio/mod_01_series_tiempo.py` | Ejecutado completo sobre `series_mensuales.csv` (`61` meses `2021-11`–`2026-11`) |
| Descomposición y estacionariedad | `data/gold/estadistica_series_resumen.json` | Aditiva elegida (`err 11.557 < 11.761`); ADF diff1 `stat = -1.7522, p = 0.4045`; CCF lag0 `r = 0.6649` |
| Competencia de modelos y ganador | `data/gold/estadistica_pronostico_modelos.csv` | Ganador **`Holt_Winters`** (`RMSE = 98.245, MAE = 68.478`) sobre `Holt`, `ARIMA(0,1,2)` y `SES` |
| Puerta 3 (Ljung-Box) y pronóstico 6 meses | `data/gold/estadistica_pronostico_futuro.csv`, `docs/figuras/01_*.png` | `Ljung-Box p(12) = 0.9274` (ruido blanco); pronóstico `283.38 -> 427.26` CVEs/mes |

---

## 3. Calidad en los Sistemas de Información (IEEE 730, CI y Disponibilidad)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Plan SQA estándar IEEE 730 y matriz reqs | `docs/calidad/plan-sqa-ieee730.md` | Completo (`REQ-01` a `REQ-10` con evidencia verificable) |
| Disponibilidad real medida desde bitácora CI | `.github/workflows/extraer.yml`, `plan-sqa-ieee730.md` | **`95.04 %`** (`7` corridas, `6` OK, `1` reparación; `MTBF = 526.38 h`, `MTTR = 27.45 h`) |
| Puerta de Calidad 2 en Integración Continua | `.github/workflows/extraer.yml`, `pyproject.toml`, `.gitattributes` | `ruff` (`0` errores), `coverage >= 60 %` (`76 %`), `pip-audit`, `gitleaks` (`0` secretos) |
| Suite de pruebas automáticas verificadas | `tests/` | **39 pruebas unitarias en `unittest`** aprobadas |

---

## 4. Issues y Hallazgos Atendidos en E1

- **CI-01 (Cerrado en `058d0e9`):** Fallo en GitHub Actions Ubuntu (`run 46548198788`) por diferencias de terminadores `CRLF/LF` y dependencia `reportlab` faltante; corregido con `.gitattributes`, escrituras forzadas `\n` y `requirements.txt`.
- **CAL-01 (Cerrado):** Detección y desvío trazado de entradas con CVSS faltante mediante imputación MAR documentada.
