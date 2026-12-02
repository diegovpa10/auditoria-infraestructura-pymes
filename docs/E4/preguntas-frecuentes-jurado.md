# Banco de Preguntas Cruzadas y Defensas Técnicas · Demo Day
## Preparación para los 5 Minutos de Preguntas del Jurado (3 Materias)

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*

Este banco reúne las **12 preguntas técnicas más probables** que formularán los docentes de **Ingeniería de Datos**, **Análisis Estadístico para Ciencia de Datos** y **Calidad en los Sistemas de Información**, con respuestas precisas respaldadas en el código y resultados reales del repositorio.

---

## Bloque I — Ingeniería de Datos

### 1. ¿Por qué usar cuarentena en Pandera en lugar de `dropna()`?
> "Eliminar registros con `dropna()` introduce sesgo de atrición silencioso y oculta fallos cuando cambia una API externa. En `src/silver/calidad.py`, `validar_con_cuarentena()` ejecuta Pandera con `lazy=True` y desvía cualquier registro que rompa una regla a `data/cuarentena/` con regla violada, columna y timestamp UTC. En la corrida productiva tenemos **0 en cuarentena**, y la puerta está probada con inyección de fallos sintéticos en `tests/`."

### 2. Si el DENUE de INEGI es público, ¿por qué anonimizan las empresas?
> "Porque en microempresas (`79.83 %` de las `119` unidades en Colima) la razón social suele contener el nombre de una persona física. Publicar un nombre real asociado a exposición crítica a ransomware vulneraría la LFPDPPP y habilitaría ataques dirigidos. En Silver aplicamos disociación irreversible determinista (`PYME-DIST-COL-001` a `119`) y documentamos Cero Datos Personales en `docs/etica-datos.md` y en los usos prohibidos del `datasheet.md`."

### 3. ¿Cómo demuestran que los 366 registros Gold vienen de fuentes reales y no son sintéticos?
> "Por trazabilidad criptográfica al `100 %`: `data/gold/linaje_registros.csv` y `trazabilidad_cve_oro.csv` enlazan cada fila analítica con su archivo comprimido original en `data/bronze/`, su fecha de ingesta UTC y su firma `SHA-256`. Además, `data/public/metadata.json` publica hashes SHA-256 verificables bajo licencia `CC-BY-4.0`."

### 4. ¿Qué pasa si en plena ejecución se cae la API del NIST o INEGI?
> "Documentamos el Plan B en `docs/E3/plan-b-resiliencia.md`: la Capa Bronze conserva copias inmutables comprimidas (`.json.gz` y `.csv`) con reintentos y retroceso exponencial (*backoff*); si una fuente externa responde 429 o 503, el pipeline conmuta de forma segura al último corte validado en Bronze manteniendo disponible el tablero y los cálculos."

---

## Bloque II — Análisis Estadístico para Ciencia de Datos

### 5. ¿Por qué ganó Holt-Winters frente a ARIMA(0,1,2) si ARIMA suele ser más complejo?
> "Porque la complejidad no garantiza menor error fuera de muestra. En `laboratorio/01_series_tiempo.ipynb` reservamos los últimos 12 meses como prueba: `Holt-Winters` obtuvo menor **`RMSE = 98.245`** y **`MAE = 68.478`** frente a `ARIMA(0,1,2)` (`RMSE = 101.056`) y `SES` (`101.464`), gracias a que captura tanto tendencia como patrón estacional aditivo (`err = 11.557 < 11.761`). Y superó la Puerta 3 con **Ljung-Box `p(12) = 0.9274 > 0.05`**, demostrando residuos de ruido blanco."

### 6. ¿Qué aporta la correlación cruzada (`CCF`) en el análisis de amenazas?
> "Mide si un repunte de volumen total anticipa o coincide con fallas críticas. Encontramos **`r = 0.6649` en `lag 0`**, lo que demuestra que las vulnerabilidades críticas suben en el mismo mes que el volumen general: no hay semanas de holgura, por eso recomendamos parchar en ventanas quincenales en lugar de esperar reportes trimestrales."

### 7. En el experimento factorial $2^3$, ¿cómo saben que la mejora de Parquet no fue ruido del sistema operativo?
> "Porque aleatorizamos el orden de las `24` corridas agrupadas en `3` bloques de réplica en `laboratorio/02_experimento_factorial.ipynb`, validamos homocedasticidad (`Levene p = 0.578`) e independencia (`Durbin-Watson = 1.6047`) y aislamos la prueba sobre copia temporal. El factor `formato_io` (`Parquet_Snappy` vs `CSV`) arrojó **`F = 115.33` (`p = 3.84e-8`)**, corroborado en el ANOVA $3 \times 3$ (`interacción F = 127.42`) y una corrida de confirmación independiente de `228.10 ± 4.99 ms`."

### 8. Su prueba Shapiro en latencias de I/O tuvo $p < 0.05$ y en multivariado Mardia/Henze-Zirkler rechazaron normalidad. ¿No invalida eso el ANOVA y el MANOVA?
> "No, precisamente para eso existe la **Puerta de Calidad 3**:
> 1. En el factorial $2^3$, ante colas ligeras de tiempo (`Shapiro p = 0.0009`), verificamos homocedasticidad (`Levene p = 0.578`), independencia (`DW = 1.6047`) y tamaño de efecto abrumador (`F = 115.33`), robustecido con confirmación experimental (`228.10 ± 4.99 ms`).
> 2. En `03_multivariado_pca_manova.ipynb`, al rechazar Mardia y Henze-Zirkler (`p = 0.0`), la puerta descarta criterios frágiles y activa automáticamente la **Traza de Pillai**, reconocida por mantener el error Tipo I en diseños balanceados (`N = 366`), obteniendo significancia contundente (`p = 5.86e-19` en macro-categorías y `p = 4.08e-49` por grupo)."

---

## Bloque III — Calidad en los Sistemas de Información

### 9. ¿Cómo midieron la disponibilidad del 95.04 % para el Sello TDL? ¿No es un número estimado?
> "No es estimado: se calculó directamente sobre la bitácora histórica real de GitHub Actions (`.github/workflows/extraer.yml`) en `docs/calidad/plan-sqa-ieee730.md`. Sobre `7` ejecuciones (`6` exitosas y `1` falla en el run `46548198788` por terminadores CRLF/LF entre Windows y Linux), medimos **`MTBF = 526.38 h`**, **`MTTR = 27.45 h`** y **`A = MTBF / (MTBF + MTTR) = 95.04 %`**, superando el mínimo de `95 %`."

### 10. ¿Qué hace exactamente su Puerta de Calidad 2 en Integración Continua?
> "Bloquea cualquier `push` que no cumpla cuatro controles automáticos en Ubuntu: estilo con **`ruff`** (`0` errores), ejecución de **`39` pruebas unitarias** exigiendo cobertura **`>= 60 %`** (actualmente **`76 %`**), auditoría de vulnerabilidades en dependencias con **`pip-audit`** y escaneo de credenciales con **`gitleaks`** (`0` secretos)."

### 11. Al ser trabajo individual sin intercambio externo de repositorio, ¿cómo cumplieron la auditoría del Sello TDL?
> "Lo dejamos documentado con total transparencia en `docs/calidad/cierre-auditoria-madurez-tdl.md`: dado que trabajé de forma individual y sin intercambio cruzado de pares en el grupo, ejecuté una **auto-auditoría técnica trazable** basada en **ISO/IEC 25010 (`9.63/10`)**, **ISO/IEC 25012 (`100 %` completitud Gold)** y los fallos reales de CI, levantando `5` hallazgos (`AUD-01` a `AUD-05`) y cerrándolos todos con evidencia de código y commits (**`0` hallazgos críticos abiertos**)."

### 12. ¿Cómo evidencian la disciplina PSP y madurez de proceso?
> "En `calidad/tiempo-diego.csv` y `calidad/defectos-diego.csv` registré por fases todo el ciclo de ingeniería (**20 sesiones = 1,865 min = `31.08 h`**) y los **5 defectos reales** encontrados y corregidos (`45 min` totales de corrección, `9.0 min` promedio), cruzado con nuestra autoevaluación frente a **MoProSoft** y **CMMI**."

### 13. ¿Por qué aplicaron MANOVA (`Wilks` y `Pillai`) en lugar de correr 6 ANOVAs separados por variable?
> "Correr `6` ANOVAs individuales con $\\alpha = 0.05$ infla la probabilidad de cometer al menos un error Tipo I a $1 - (1 - 0.05)^6 = 26.49\\,\\%$ y desperdicia la matriz de covarianzas entre volumen (`total_cves`), severidad (`cvss_promedio`, `cvss_max`) y explotación activa (`conteo_kev_catalogo`). **MANOVA** prueba las 6 dimensiones juntas controlando el error global en $5\\,\\%$, y su lectura complementaria (`PC1 = 50.41 %` exposición cotidiana vs `PC2 = 24.65 %` criticidad KEV) se muestra directamente en la Pestaña 4 del tablero."

### 14. ¿Qué precio cobran y cuánto les cuesta operar esto cada mes?
> "Al operar en GitHub Actions + Streamlit Community Cloud (`CC-BY-4.0`) y Parquet columnar, el **costo de infraestructura es `$0 MXN/mes`** (`$320 MXN/mes` si se despliega en VPS dedicado privado) más **`$1,200 MXN/mes`** de curación técnica (`~2 h/mes`), totalizando **`$1,520 MXN/mes`**. Con membresías a cámaras industriales como CANACINTRA en **`$3,500 MXN/mes`**, reportes actuariales para aseguradoras en **`$8,500 MXN/mes`** o licencias PYME de **`$350 MXN/mes`**, alcanzamos **punto de equilibrio desde el primer cliente institucional**."
