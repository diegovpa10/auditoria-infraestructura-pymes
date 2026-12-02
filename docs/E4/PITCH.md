# Guion Oficial de Pitch · Demo Day (7 Minutos)
## Observatorio de Ciberseguridad e Infraestructura PYME de Colima

* **Autor y Ponente:** Diego Vargas Pérez Arce *(Trabajo individual)*
* **Tiempo asignado:** `7:00` minutos de exposición + `5:00` minutos de preguntas cruzadas
* **Audiencia:** Jurado Docente (Ingeniería de Datos · Análisis Estadístico · Calidad en los SI) · TecNM Colima
* **Estrategia Visual:** Alternar `docs/E4/diapositivas.html` (contexto/cierre) con la **página pública de Streamlit (`tablero/app.py`)** en vivo y [reporte-inteligencia-cliente.pdf](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/reporte-inteligencia-cliente.pdf).

---

### Cronograma de Tiempo

| Minuto | Bloque Temático | Pantalla / Recurso | Enfoque Principal |
| :---: | :--- | :--- | :--- |
| **0:00 - 1:00** | 1. El Problema Oculto en Colima | Slide 1 y 2 | `119` PYMES químicas (`79.8 %` microempresas sin TI), falsa sensación de seguridad y 6 familias tecnológicas. |
| **1:00 - 2:00** | 2. Arquitectura Medallion + Calidad | Slide 3 | `Bronze -> Silver -> Gold -> Public`, Pandera + cuarentena (`0` errores), Cero PII y linaje `100 %`. |
| **2:00 - 4:30** | 3. Demo en Vivo: Tablero Streamlit | **Página Streamlit (`tablero/app.py`)** | Pestaña 1 (**Sello TDL** `95.04 %` disp.), Pestaña 2 (**Holt-Winters** `283->427`), Pestaña 3 (**ANOVA $2^3$ & `3.96x`**), Pestaña 4 (**Mapa Colima + PCA `75.06 %`**). |
| **4:30 - 5:45** | 4. Laboratorio Estadístico y Normas ISO | Slide 5 y 6 | `Ljung-Box p=0.927`, `Parquet F=115.33`, `MANOVA Pillai p=5.86e-19`, `IEEE 730`, `ISO 25010 (9.63/10)` / `25012 (100 %)`, PSP (`31.08 h`). |
| **5:45 - 7:00** | 5. Reporte Cliente (2 p.), Negocio y Cierre | Slide 7 y 8 + **PDF Cliente 2 págs.** | 4 recomendaciones gerenciales, dataset `CC-BY-4.0`, modelo B2B/B2G y cierre con etiqueta `e4`. |

---

### Libreto Palabra por Palabra

#### Minuto 0:00 – 1:00 | Bloque 1: Problema Regional
> *(Diapositiva 1 y 2 en pantalla)*
>
> "Buenos días, miembros del jurado. Soy **Diego Vargas Pérez Arce** y presento como proyecto individual el **Observatorio de Ciberseguridad e Infraestructura para PYMES de Colima**.
>
> En nuestro estado operan **119 empresas dedicadas al comercio químico y agroindustrial** según el INEGI, y el **79.8 % son microempresas** de cero a cinco empleados. No tienen departamento de sistemas ni presupuestos de ciberseguridad; asumen que están a salvo porque nunca ven alertas, pero en realidad carecen de telemetría. En lugar de invadir sus redes privadas, construí un observatorio no invasivo que monitorea las 6 familias de tecnología que realmente usan: **Windows y Office**, cámaras IP, módems, herramientas de soporte remoto, impresoras y Contpaqi."

#### Minuto 1:00 – 2:00 | Bloque 2: Arquitectura Medallion y Gobernanza
> *(Diapositiva 3 en pantalla)*
>
> "Toda la ingeniería sigue el patrón **Medallion**:
> En **Bronze** capturamos de forma automatizada fuentes reales —**NIST NVD v2.0**, **CISA KEV** e **INEGI DENUE**— selladas con hashes SHA-256.
> En **Silver** limpiamos `803` duplicados para quedarnos con **2,024 CVEs válidos** protegidos por contratos **Pandera** con desvío a cuarentena (`0` registros defectuosos reales) y disociación total de identidad: eliminamos razones sociales, teléfonos y correos, reemplazándolos por seudónimos `PYME-DIST-COL-001` a `119`.
> Y en **Gold** construimos **61 meses continuos (`2021-11` a `2026-11`)**, `366` observaciones con **100 % de linaje rastreable** y diccionario documentado."

#### Minuto 2:00 – 4:30 | Bloque 3: Demostración en Vivo sobre la Página de Streamlit
> *(Cambiar de pestaña al **Tablero Público en Streamlit**)*
>
> "Para que un tomador de decisiones no dependa de una terminal, todo converge en este **tablero público en Streamlit**:
> 1. *(Pestaña 1 — Resumen & Sello TDL)* Aquí vemos las cuatro métricas principales, podemos **simular en vivo un lote nuevo pasando la puerta Pandera (`esquema_gold`) que actualiza el tablero y desvía anómalos a cuarentena**, y comprobamos nuestro **Sello TDL**: **95.04 % de disponibilidad medida en GitHub Actions**, **100 % de completitud en Capa Oro** bajo ISO/IEC 25012, **76 % de cobertura** en `40` pruebas automáticas y **0 secretos expuestos** con Gitleaks.
> 2. *(Pestaña 2 — Pronóstico)* Aquí traducimos el laboratorio de series de tiempo a lenguaje de negocio: tras comparar SES, Holt, Holt-Winters y ARIMA sobre los últimos 12 meses, ganó **Holt-Winters** (`RMSE = 98.245`) con ruido blanco validado por **Ljung-Box (`p = 0.927`)**, proyectando un repunte de **283 a 427 alertas mensuales** para los próximos seis meses. Además comprobamos que el **73.6 % de las fallas (`1,490` de `2,024`)** ocurren en Windows y Office cotidiano, no solo en ERP especializados.
> 3. *(Pestaña 3 — Experimento & Optimización)* Aquí demostramos con un diseño factorial $2^3$ aleatorizado y un ANOVA $3 \times 3$ que migrar a **Apache Parquet Snappy** es estadísticamente dominante (`F = 115.33, p = 3.84e-8`), logrando **3.96x mayor velocidad** en discretización Gold (`11.38 → 2.87 ms`), **-76.73 % de espacio en disco** y **15.67 MB de RAM pico** medidos con `tracemalloc`.
> 4. *(Pestaña 4 — Mapa Colima & PCA)* Y en territorio vemos las `119` PYMES distribuidas en los `10` municipios —con **Tecomán (`40`) y Colima (`27`)** concentrando más de la mitad—, junto al **mapa multivariado PCA** donde dos componentes explican el **`75.06 %` de la varianza** y el **MANOVA con Traza de Pillai robusta (`p = 5.86e-19`)** confirma perfiles distintos entre amenaza cotidiana y olas de explotación activa.
> 5. *(Pestaña 5 — Datos Abiertos)* Finalmente, cualquier investigador puede descargar aquí mismo los datasets certificados con licencia **`CC-BY-4.0`**."

#### Minuto 4:30 – 5:45 | Bloque 4: Rigor Estadístico y Calidad (IEEE 730, ISO, PSP)
> *(Diapositiva 5 y 6 en pantalla)*
>
> "Detrás del tablero, el **Sello TDL** se sustenta en auditoría formal de código y datos:
> * **Análisis Estadístico:** Ningún modelo se aceptó sin **Puerta de Calidad 3**: validación de residuos por Ljung-Box en series, Levene y Durbin-Watson en el factorial $2^3$, y pruebas de normalidad multivariada Mardia y Henze-Zirkler que activaron automáticamente la **Traza de Pillai** cuando detectaron asimetría natural.
> * **Calidad en los Sistemas de Información:** Documentamos el **Plan SQA IEEE 730**, calculamos **`MTBF = 526.38 h` y `MTTR = 27.45 h`** directamente de las corridas de GitHub Actions, evaluamos las 8 características de **ISO/IEC 25010 (`9.63/10`)**, comprobamos **MoProSoft/CMMI**, cerramos `5` hallazgos en auto-auditoría interna (`0` críticos abiertos) y llevamos disciplina **PSP** completa (`31.08 h` medidas y `5` defectos corregidos en `45 min`)."

#### Minuto 5:45 – 7:00 | Bloque 5: Reporte al Cliente, Sostenibilidad y Cierre
> *(Mostrar `docs/reporte-inteligencia-cliente.pdf` y Diapositiva 7 y 8)*
>
> "Finalmente, este es nuestro **Reporte Ejecutivo para Gerencia de exactamente 2 páginas**: resume los 3 hallazgos principales y entrega 4 acciones inmediatas de bajo costo —parcheo quincenal en Windows/Office, aislamiento de cámaras IP/módems, doble factor en soporte remoto y jornadas focalizadas en Tecomán, Colima y Manzanillo—.
>
> Y en términos económicos es completamente defendible: operar en GitHub Actions y Streamlit Cloud cuesta **`$0 MXN` en nube** (o **`$320 MXN/mes`** en VPS privado) más **`$1,200 MXN/mes`** de curación técnica (`$1,520 MXN/mes` totales). Con membresías a cámaras industriales como CANACINTRA en **`$3,500 MXN/mes`**, suscripciones actuariales para aseguradoras en **`$8,500 MXN/mes`** o planes PYME en **`$350 MXN/mes`**, el **punto de equilibrio se logra desde el primer cliente institucional**. Soy Diego Vargas Pérez Arce; todo queda público bajo la etiqueta oficial **`e4`**. Muchas gracias."
