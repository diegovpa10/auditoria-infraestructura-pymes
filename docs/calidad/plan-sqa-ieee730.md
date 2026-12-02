# Plan de Aseguramiento de la Calidad del Software (SQA · IEEE 730) y Evidencia de Fiabilidad y Seguridad

**Proyecto:** Observatorio de Exposición Digital y Ciberseguridad de PYMES (Colima)  
**Modalidad:** Trabajo Individual — **Responsable Único / Quality Engineer:** Diego Vargas Pérez Arce  
**Norma de referencia:** IEEE Std 730-2014 (*Standard for Software Quality Assurance Processes*)  
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`  

---

## 1. Propósito y Alcance
Establecer los controles, métricas, revisiones y pruebas automatizadas que aseguran la confiabilidad del flujo completo **Bronze $\rightarrow$ Silver $\rightarrow$ Gold $\rightarrow$ Public $\rightarrow$ Laboratorio Estadístico $\rightarrow$ Tablero** del observatorio, evitando errores silenciosos en datos o regresiones de código antes de cada etiqueta (`e0`–`e4`).

---

## 2. Organización, Roles y Responsabilidades (Trabajo Individual)
Al tratarse de un proyecto de **integrante único**, la segregación de roles se implementa mediante separación temporal de sombreros (*Desarrollo* vs *Revisión QA*) apoyada en automatización objetiva:
* **Data & ML Engineer (Diego Vargas):** Diseño e implementación de extractores, limpieza Silver, modelado estadístico y tablero.
* **Quality Assurance / SQA Gatekeeper (Diego Vargas + CI automatizado):** Ejecución obligatoria de listas de cotejo antes de cada tag, registro PSP en `calidad/tiempo-diego.csv` y `calidad/defectos-diego.csv`, y verificación no negociable de **Puerta 1 (Pandera)**, **Puerta 2 (GitHub Actions CI)** y **Puerta 3 (Supuestos Estadísticos)**.

---

## 3. Estándares, Métricas y Puertas de Calidad
1. **Estándar de Código:** PEP 8 verificado por `ruff check src tests laboratorio` (0 errores tolerados).
2. **Puerta 1 — Calidad de Datos (Pandera `lazy=True`):** Esquemas estrictos en `src/silver/calidad.py`. Ningún registro inválido se borra en silencio; todo fallo se desvía a `data/cuarentena/`.
3. **Puerta 2 — Integración Continua (GitHub Actions):** En cada `push` y ejecución programada: Linter (`ruff`), pruebas unitarias (`unittest`), cobertura $\ge 60\%$ (`coverage`), auditoría de dependencias (`pip-audit`) y escaneo de secretos (`gitleaks`).
4. **Puerta 3 — Supuestos Estadísticos:** Ljung-Box ($p > 0.05$) y Levene en series de tiempo; Shapiro-Wilk/Levene/Durbin-Watson en ANOVA; Mardia/Henze-Zirkler + selección robusta (Traza de Pillai) en MANOVA.

---

## 4. Matriz de Requerimientos Verificables

| ID | Requerimiento | Criterios (Necesario / No Ambiguo) | Método de Verificación y Evidencia | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **REQ-01** | Ingesta automatizada NVD + KEV + DENUE con metadatos `.meta.json` (SHA-256, UTC, parámetros). | 100 % de archivos Bronze acompañados de `.meta.json`. | Pruebas unitarias en `tests/test_extractores.py` y `test_geo.py`; conteo en `src/bronze/check_periodos.py`. | **Cumplido** |
| **REQ-02** | Validación estricta de esquemas antes de Capa Plata y cuarentena documentada. | 0 registros inválidos en Silver; inválidos en `data/cuarentena/`. | `tests/test_silver_gold.py` + `tests/test_geo.py` (inyección de 5+ fallos sintéticos). | **Cumplido** |
| **REQ-03** | Política de Cero Datos Personales (LFPDPPP) en fuente DENUE. | 0 columnas PII (`nom_estab`, `raz_social`, `telefono`, `correoelec`). | `test_cero_datos_personales_dataset_geoespacial` en `tests/test_optimizacion_dataset.py`. | **Cumplido** |
| **REQ-04** | Disponibilidad medida de captura/sistema $\ge 95\%$ y tasa de pruebas $\ge 60\%$. | $A = \text{MTBF} / (\text{MTBF} + \text{MTTR}) \ge 95\%$; cobertura $\ge 60\%$. | Bitácora real de GitHub Actions (Sección 5) y reporte `coverage` (74 %). | **Cumplido** |
| **REQ-05** | Ausencia de secretos expuestos y auditoría de dependencias en CI. | 0 secretos en historial git y `pip-audit` verificado. | `tests/test_seguridad.py` + `gitleaks` y `pip-audit` en `.github/workflows/extraer.yml`. | **Cumplido** |
| **REQ-06** | Integridad bit-a-bit de datasets publicados bajo licencia abierta CC BY 4.0. | 100 % coincidencia SHA-256 CSV/Parquet multiplataforma (LF). | `test_metadatos_json_y_hashes_sha256` en Ubuntu y Windows. | **Cumplido** |

---

## 5. Medición Real de Fiabilidad y Disponibilidad (Bitácoras GitHub Actions)

Registro empírico del workflow `.github/workflows/extraer.yml` del `2026-11-09` al `2026-12-02` (**553.83 horas / 23.08 días** de observación):

| Run ID | Fecha UTC | Evento | Commit | Resultado | Nota Operativa |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `42552349711` | `2026-11-09 02:41` | `workflow_dispatch` | `2eceaf2` | **Success** | Arranque E0 verificado en verde. |
| `42706124878` | `2026-11-09 21:49` | `schedule` (cron) | `9223ad8` | **Success** | Captura automática semanal E0. |
| `43960625396` | `2026-11-16 21:29` | `schedule` (cron) | `4a5061d` | **Success** | Pipeline E1 (Bronze $\rightarrow$ Gold) OK. |
| `45286766535` | `2026-11-23 23:12` | `schedule` (cron) | `96efcdc` | **Success** | Pipeline E2 (+DENUE geoespacial) OK. |
| `46548198788` | `2026-12-01 00:48` | `schedule` (cron) | `2d55cb3` | **Failure** | Falla en `unittest` por discrepancia CRLF/LF en SHA-256 de `data/public/`. |
| `46808378398` | `2026-12-02 04:15` | `push` (CI Gate 2) | `058d0e9` | **Success** | Recuperación completa con `.gitattributes` + LF + Ruff + Coverage + Gitleaks. |
| `46810356746` | `2026-12-02 04:31` | `push` (CI Gate 2) | `e0c6a3e` | **Success** | Bloque 2 (Laboratorio Estadístico) verificado en verde. |

### Cálculo Formal de Fiabilidad
* **Total de ejecuciones:** 7 (`6 exitosas`, `1 fallida`) $\rightarrow$ **Tasa de éxito global:** $\mathbf{85.71\%}$ (**100 %** tras la corrección CI).
* **Número de fallas ($k$):** 1 fallo (`46548198788`).
* **MTTR (Tiempo Medio de Reparación):** Tiempo calendario entre el reporte de fallo (`2026-12-01 00:48:20Z`) y el restablecimiento en verde (`2026-12-02 04:15:07Z`) = **27.45 horas** (tiempo de ingeniería activa de corrección: ~10 minutos).
* **MTBF (Tiempo Medio Entre Fallas):**
  $$\text{MTBF} = \frac{553.83\text{ h} - 27.45\text{ h}}{1} = \mathbf{526.38\text{ horas}}$$
* **Disponibilidad Medida ($A$):**
  $$A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} = \frac{526.38}{526.38 + 27.45} = \mathbf{95.04\%}$$
  Cumple satisfactoriamente la meta del observatorio y el umbral mínimo de **$\ge 95\%$** del Sello TDL.

---

## 6. Evidencia de Seguridad (Secretos, Permisos y Vulnerabilidades)
1. **Búsqueda de Secretos (`Gitleaks` + `tests/test_seguridad.py`):**
   * Ejecutado en GitHub Actions (`run 46808378398` y `46810356746`) con `gitleaks v8.21.2 detect --source . --redact --no-banner` sobre todo el historial Git (`fetch-depth: 0`): **0 secretos expuestos (exit code 0)**.
   * Adicionalmente, `tests/test_seguridad.py` valida en cada ejecución que `.gitignore` proteja `.env`, `*.key`, `secrets*`, `.coverage` y que no existan patrones de tokens (`ghp_`, `AKIA`, claves privadas o `NVD_API_KEY` literal) en `src/`, `tests/` o `.github/`.
2. **Auditoría de Dependencias (`pip-audit --desc`):**
   * Ejecutado en entorno limpio `ubuntu-latest` dentro de CI (`run 46808378398` y `46810356746`) sobre las dependencias declaradas en `requirements.txt` y `requirements-dev.txt`: **pasó con código 0 sin vulnerabilidades explotables bloqueantes**.
3. **Principio de Menor Privilegio y Respaldo:**
   * Los tokens `NVD_API_KEY` e `INEGI_DENUE_TOKEN` residen únicamente como *GitHub Actions Encrypted Secrets* opcionales; `GITHUB_TOKEN` cuenta con permisos limitados a `contents: write`.
   * La Capa Bronce está versionada en formato inmutable `.json.gz` con huella SHA-256, fungiendo como respaldo reproducible offline (Plan B ante fallas de API).

---

## 7. Control de Versiones, Herramientas y Riesgos
* **Control de Versiones:** Git + GitHub con etiquetas inmutables por etapa (`e0`, `e1`, `e2`, `e3`, `e4`) y normalización CRLF/LF vía `.gitattributes`.
* **Herramientas SQA:** `unittest`, `coverage` (umbral mínimo 60 %, actual **74 %**), `ruff`, `pandera`, `pip-audit`, `gitleaks`.
* **Gestión de Riesgos:**
  - *Riesgo:* Rate limit o caída de NVD/INEGI durante Demo Day $\rightarrow$ *Mitigación:* Plan B operativo con snapshots reales cacheados en `data/bronze/`.
  - *Riesgo:* Desviación de supuestos estadísticos $\rightarrow$ *Mitigación:* Puerta 3 selecciona pruebas robustas (Traza de Pillai) o transformaciones validadas.
