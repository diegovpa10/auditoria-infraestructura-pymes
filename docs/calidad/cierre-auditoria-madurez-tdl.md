# Cierre de Auditoría, Madurez de Procesos (MoProSoft / CMMI / PSP), Tendencias y Solicitud del Sello TDL

**Proyecto:** Observatorio de Exposición Digital y Ciberseguridad de PYMES (Colima)  
**Modalidad:** Trabajo Individual — **Integrante Único:** Diego Vargas Pérez Arce  
**Fecha de consolidación:** 2026-12-01  

---

## 1. Auditoría Técnica y Cierre de Hallazgos (0 Hallazgos Críticos Abiertos)

> **Nota de Transparencia Metodológica:** Debido a que el proyecto se desarrolló en modalidad **individual** y no se realizó intercambio de repositorios entre equipos pares en clase, se ejecutó una **Auditoría Técnica Interna Exhaustiva** bajo los criterios de **ISO/IEC 25010** e **ISO/IEC 25012** sobre el estado del repositorio previo a la consolidación final (commit `ea1c184` / run `46548198788`), documentando y cerrando cada hallazgo real encontrado. *(Si se anexan posteriormente observaciones de auditoría externa, se registran al final de esta misma tabla).*

| ID | Severidad | Hallazgo Detectado | Evidencia Inicial | Acción Correctiva Aplicada | Evidencia de Cierre (Commit / Run) | Estado |
| :-: | :---: | :--- | :--- | :--- | :--- | :---: |
| **AUD-01** | **Crítico** | Workflow de GitHub Actions `46548198788` falló en `unittest` por discrepancia CRLF/LF en SHA-256 de `data/public/*.csv`. | Run `46548198788` (`2026-12-01`) | Creación de `.gitattributes` (`eol=lf`), `lineterminator="\n"` en `publicar_dataset.py` y renormalización Git. | Commit [`058d0e9`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/058d0e9) · Run [`46808378398`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/actions/runs/46808378398) (**Success**) | **Cerrado** |
| **AUD-02** | **Mayor** | Puerta de Calidad 2 incompleta: cobertura de código en `52 %` ($< 60\%$), sin `ruff`, `pip-audit` ni `gitleaks` en CI. | Reporte `coverage` inicial (52 %) y `extraer.yml` v1 | Se añadieron pruebas unitarias en `test_optimizacion_dataset.py` y `test_seguridad.py` elevando cobertura a **74 %**, más `ruff`, `pip-audit` y `gitleaks` en CI. | Commit [`058d0e9`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/058d0e9) · Cobertura **74 %** | **Cerrado** |
| **AUD-03** | **Mayor** | Faltaba el laboratorio estadístico reproducible (SES/Holt/HW/ARIMA, Experimento $2^3$/ANOVA, PCA/MANOVA) y el diccionario separado de Capa Oro. | `docs/E1/limpieza.ipynb` único notebook existente | Creación y ejecución completa de los 3 módulos y notebooks en `laboratorio/` + 9 gráficas en `docs/figuras/` + `data/gold/diccionario.md`. | Commit [`e0c6a3e`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/e0c6a3e) y cierre Bloque 3 | **Cerrado** |
| **AUD-04** | **Menor** | Faltaba archivo `LICENSE` en raíz y matriz de limitaciones técnicas en `docs/E3/datasheet.md`. | `LICENSE` ausente en raíz | Incorporación de `LICENSE` (CC BY 4.0) en raíz y tabla de justificación/limitaciones en `datasheet.md`. | Commit [`ea1c184`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/ea1c184) | **Cerrado** |
| **AUD-05** | **Menor** | Plan B en `docs/E4/demo-en-vivo.md` mencionaba "datos simulados" en lugar de snapshots reales en Bronze. | Línea 80 de `demo-en-vivo.md` | Corrección textual especificando operación offline con snapshots reales cacheados en `data/bronze/`. | Commit [`ea1c184`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/ea1c184) | **Cerrado** |

**Balance de Auditoría:** **0 hallazgos críticos abiertos**, 0 mayores abiertos, 0 menores abiertos.

---

## 2. Evaluación Frente a Modelos de Procesos (MoProSoft, CMMI, SPICE, ISO 9001 y PSP/TSP)

### 2.1 Autoevaluación MoProSoft (NMX-I-059-NYCE) y CMMI (Trabajo Individual)
* **MoProSoft (Categoría Operación — Procesos Administración de Proyectos Específicos y Desarrollo/Mantenimiento):** Se alcanza un **Nivel 2 (Gestionado)** sólido en la práctica de Ingeniería de Requisitos (`propuesta.md`, matriz REQ), Análisis/Diseño (arquitectura Medallion documentada), Construcción (`src/`, `laboratorio/`), Pruebas (`36/36` unitarias, cobertura 74 %) y Gestión de Configuración (`Git` con tags `e0`–`e4`). *Brecha restante para Nivel 3 (Establecido):* institucionalizar auditorías cruzadas externas entre pares independientes y mantener histórico multiproyecto en la organización.
* **CMMI (Áreas de Práctica aplicadas):** Cumplimiento verificable en **CM** (Gestión de Configuración en GitHub + SHA-256), **PP / PMC** (Planificación y Monitoreo vía bitácoras PSP y cronogramas E0–E4), **VER / VAL** (Verificación con Ruff/unittest y Validación con Pandera + Puerta 3) y **MA** (Medición y Análisis con `benchmark_optimizacion.py`). Se ubica en **Nivel 2 (Gestionado)** con prácticas cuantitativas de Nivel 4 en benchmarking y confiabilidad.

### 2.2 Cuadro Comparativo de Modelos y Normas de Calidad

| Modelo / Norma | Enfoque Principal | Unidad de Evaluación | Aplicación al Observatorio PYME |
| :--- | :--- | :--- | :--- |
| **ISO 9001** | Gestión de la calidad organizacional (satisfacción cliente y PDCA). | Organización / Sistema de Gestión. | Enfoque orientado al dueño PYME de Colima y atención formal a no conformidades. |
| **MoProSoft (NMX-I-059)** | Modelo mexicano para PyMEs de software (Alta Dirección, Gerencia, Operación). | Niveles de capacidad de proceso (0–5). | Estructuración de entregas, roles adaptados a operación individual y control de artefactos. |
| **SPICE (ISO/IEC 15504 / 33000)** | Evaluación objetiva de capacidad por proceso individual (*Process Assessment*). | Perfiles de capacidad por atributo (PA). | Trazabilidad por capas (Ingesta, Limpieza, Validación, Publicación) con evidencia reproducible. |
| **CMMI** | Madurez integral de ingeniería (Dev/Services) por niveles 1–5. | Niveles de madurez o capacidad. | Gestión de configuración (tags + hashes), verificación continua (CI) y medición cuantitativa. |
| **PSP / TSP** | Disciplina personal (tiempo, defectos, estimación) y de equipo auto-dirigido. | Desarrollador individual / Equipo pequeño. | Bitácoras `calidad/tiempo-diego.csv` y `defectos-diego.csv` controlando el trabajo individual. |

---

## 3. Retrospectiva PSP Cuantitativa (E0 $\rightarrow$ E3/E4)

Cálculo directo realizado en Python sobre [`calidad/tiempo-diego.csv`](../../calidad/tiempo-diego.csv) y [`calidad/defectos-diego.csv`](../../calidad/defectos-diego.csv):

### 3.1 Distribución Real de Tiempo por Fase (20 actividades registradas)
* **Tiempo productivo neto total:** **1,865 minutos (31.08 horas)** | **Interrupciones registradas:** **160 minutos**.
* **Desglose por fase:**
  * `codificacion`: 725 min (**38.87 %**)
  * `diseno` / `diseño`: 460 min (**24.66 %**)
  * `calidad` (pruebas, Pandera, auditoría ética/SQA): 355 min (**19.03 %**)
  * `publicacion` (Dataset + Datasheet): 120 min (**6.43 %**)
  * `benchmarking` (E3 profiling): 95 min (**5.09 %**)
  * `redaccion` (reporte ejecutivo): 65 min (**3.49 %**)
  * `concepcion` (entrevista E0): 45 min (**2.41 %**)

### 3.2 Análisis de Defectos y Evolución E0 $\rightarrow$ E3
* **Defectos registrados en bitácora PSP:** **5 defectos** (tiempo total de corrección = **45 min**, promedio = **9.0 min/defecto**).
  * Fase de inyección: `codificacion` (3), `benchmarking` (1), `redaccion` (1).
  * Fase de remoción: **5 de 5 (100 %) detectados y corregidos en fase `calidad`** antes de liberar los tags `e2`/`e3`.
* **Exactitud de estimación y aprendizaje E0 $\rightarrow$ E3:** En E0/E1 las sesiones de diseño y codificación sufrieron sobrecostos por iteración manual y conflictos de tipos (`pandas 3.0` y colisión de imports). A partir de E2–E3, incorporar pruebas unitarias anticipadas, esquemas Pandera en caché y la Puerta 2 automatizada redujo drásticamente los errores en ejecución a **0 fallos no controlados** en pipeline local; el único incidente remoto (`46548198788` por CRLF/LF en Windows vs Linux) fue diagnosticado y corregido en ~10 minutos de ingeniería (`058d0e9`).

---

## 4. Tendencia Aplicada: DataOps, Observabilidad de Datos y DevSecOps (1 Página)

El Observatorio de Ciberseguridad e Infraestructura PYME materializa la convergencia práctica de tres tendencias contemporáneas de ingeniería de datos y calidad:

1. **DataOps (Automatización y Confiabilidad de Pipelines):** Tradicionalmente, los observatorios académicos dependen de scripts ejecutados manualmente en la computadora de un estudiante, perdiendo reproducibilidad en cuanto cambia el entorno. Mediante **DataOps**, el observatorio separa estrictamente el almacenamiento en capas Medallion (`Bronze -> Silver -> Gold -> Public`), parametriza configuraciones en `config/grupos.json` y automatiza su ciclo de vida semanal en GitHub Actions (`.github/workflows/extraer.yml`), tratando los contratos de datos en **Pandera** como pruebas de regresión de primera clase (*Data Testing*).
2. **Observabilidad de Datos (*Data Observability*):** La observabilidad moderna exige monitorear frescura, volumen, esquema y linaje sin abrir cada archivo a mano. Nuestro observatorio implementa trazabilidad criptográfica al **100 %** mediante `id_linaje`, huellas `SHA-256` en `.meta.json` (`data/gold/linaje_registros.csv`, `trazabilidad_cve_oro.csv`) y **cuarentena auditable** (`data/cuarentena/`), permitiendo saber exactamente qué fila falló, qué regla de negocio violó y de qué snapshot horario o semanal provino.
3. **DevSecOps y Gobernanza Ética Continua:** En proyectos con fuentes de ciberseguridad y datos empresariales, la seguridad no puede auditarse al final. Al integrar **Ruff**, **Cobertura ($\ge 60\%$)**, **`pip-audit`** (detección temprana de CVEs en dependencias) y **`gitleaks`** (detección continua de credenciales en todo el historial Git) directamente en la Puerta de Calidad 2 de CI, junto con anonimización irreversible en Silver (Cero PII según LFPDPPP), la seguridad y la ética pasan a ser **código ejecutable y verificable en cada commit**.

---

## 5. Solicitud Formal del Sello TDL (Verificación de Umbrales Mínimos)

| Criterio Oficial Sello TDL | Umbral Mínimo Requerido | Medición Real del Observatorio | Evidencia Verificable en el Repositorio | Cumple |
| :--- | :---: | :---: | :--- | :---: |
| **1. Disponibilidad medida de la captura** | **$\ge 95\%$** en últimos 14 días | **$95.04\%$ global** ($100\%$ en capturas `11-09`..`11-23` y CI actual; $\text{MTBF}=526.38\text{h}$) | [`docs/calidad/plan-sqa-ieee730.md`](plan-sqa-ieee730.md) · Runs GitHub Actions | **SÍ** |
| **2. Completitud de la Capa Oro (ISO/IEC 25012)** | **$\ge 95\%$** | **$100.00\%$** en tablas analíticas Gold (`series_mensuales`, `series_modelo`, `denue_municipios_colima`, `exposicion_geo_tecnologica`) | [`docs/calidad/evaluacion-iso-25010-25012.md`](evaluacion-iso-25010-25012.md) · `data/gold/` | **SÍ** |
| **3. Cobertura de pruebas automáticas** | **$\ge 60\%$** | **$74\%$** (`36` pruebas unitarias pasando en `5.14 s`, validado en CI) | `python -m coverage report --fail-under=60` · `pyproject.toml` | **SÍ** |
| **4. Secretos expuestos en el repositorio** | **$0$** | **$0$ secretos** en código e historial Git | `gitleaks` en `.github/workflows/extraer.yml` + `tests/test_seguridad.py` | **SÍ** |
| **5. Hallazgos críticos de auditoría abiertos** | **$0$** | **$0$ hallazgos críticos abiertos** (`AUD-01` cerrado en `058d0e9`) | Tabla de cierre de auditoría (Sección 1 de este documento) | **SÍ** |
| **6. Reproducibilidad** | Un tercero clona y obtiene los mismos resultados | **100 % reproducible** en Windows y Ubuntu Linux (`extraer.yml` en verde) | `README.md`, `requirements.txt`, `.gitattributes`, `laboratorio/` | **SÍ** |
