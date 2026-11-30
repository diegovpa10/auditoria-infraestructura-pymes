# Ficha Técnica de Entrega E3 · Optimización Medida del Pipeline, Dataset Publicado y Datasheet

**Proyecto:** Observatorio de exposición digital de pymes de distribución (Colima)  
**Equipo:** Diego Vargas  
**Fecha:** 2026-11-29  
**Etiqueta objetivo:** `e3`  
**Ponderación:** 15 % de la Unidad 4  

---

## 1. Inventario de Entregables E3

| Requisito E3 | Implementación en el repositorio | Descripción y Enlace |
| :--- | :--- | :--- |
| **1. Optimización Medida del Pipeline** | [`src/benchmark/benchmark_optimizacion.py`](../../src/benchmark/benchmark_optimizacion.py)<br>[`data/gold/metricas_optimizacion.csv`](../../data/gold/metricas_optimizacion.csv)<br>[`data/gold/metricas_optimizacion.json`](../../data/gold/metricas_optimizacion.json) | Módulo formal de benchmarking con `time.perf_counter()` y `tracemalloc`. Cuantifica antes vs. después en tiempo de ejecución (vectorización con `np.select`), huella de memoria RAM (downcasting numérico y tipos `category`), almacenamiento en disco y velocidad de lectura I/O (Apache Parquet vs CSV) y reducción de errores. |
| **2. Publicación de Dataset Curado** | [`data/public/`](../../data/public/)<br>[`src/publish/publicar_dataset.py`](../../src/publish/publicar_dataset.py) | Conjunto de datos limpio, curado y versionado (v1.0.0) disponible en formatos duales CSV y Apache Parquet comprimido con Snappy, acompañado de `metadata.json` con hashes SHA-256 de integridad y `LICENSE.txt`. |
| **3. Licencia Abierta** | [`data/public/LICENSE.txt`](../../data/public/LICENSE.txt) | Licencia internacional abierta **Creative Commons Attribution 4.0 International (CC BY 4.0)**, autorizando la libre reutilización, adaptación y redistribución con fines académicos, gubernamentales o comerciales. |
| **4. Ficha Técnica Estandarizada (Datasheet)** | [`docs/E3/datasheet.md`](datasheet.md) | Datasheet for Datasets completo siguiendo el estándar de Gebru et al. (CACM, 2021): Motivación, Composición, Proceso de Recolección, Preprocesamiento, Usos Recomendados/Prohibidos, Distribución y Mantenimiento. |
| **5. Ficha de Entrega y Relatoría de Etapa** | `docs/E3/ENTREGA.md`<br>[`docs/relatoria-E3.md`](../relatoria-E3.md) | Documentación consolidada de auditoría, bitácora de profiling, análisis de cuellos de botella y lecciones aprendidas. |
| **6. Pruebas Unitarias Automatizadas** | [`tests/test_optimizacion_dataset.py`](../../tests/test_optimizacion_dataset.py) | Suite completa de 19 pruebas unitarias automatizadas verificando paridad de optimización, integridad de Parquet, consistencia del dataset publicado y cumplimiento del estándar Datasheet. |
| **7. Registro de Calidad PSP** | [`calidad/tiempo-diego.csv`](../../calidad/tiempo-diego.csv)<br>[`calidad/defectos-diego.csv`](../../calidad/defectos-diego.csv) | Bitácora de tiempos de concepción, profiling, optimización, publicación y defectos corregidos de la etapa E3. |

---

## 2. Comparativa Cuantitativa Formal: Antes vs. Después

Las métricas fueron recolectadas mediante el script automatizado [`src/benchmark/benchmark_optimizacion.py`](../../src/benchmark/benchmark_optimizacion.py) y persistidas en [`data/gold/metricas_optimizacion.csv`](../../data/gold/metricas_optimizacion.csv):

| Dimensión Evaluada | Métrica Específica | Antes (Línea Base) | Después (Optimizado) | Mejora Obtenida (%) | Factor de Aceleración / Reducción |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Tiempo de Ejecución** | Discretización Riesgo Mensual Gold | 13.01 ms | 4.48 ms | **+65.59 %** | **2.91x más rápido** |
| **Tiempo de Ejecución** | Discretización CVSS Silver | 1.77 ms | 1.95 ms | -10.33 % (overhead NumPy en $N < 1000$) | Paridad algorítmica 100 % comprobada |
| **Consumo de Memoria** | Huella en RAM Capa Oro (Series Mensuales) | 139.43 KB | 81.68 KB | **-41.42 %** | **1.71x menor memoria** |
| **Consumo de Memoria** | Huella en RAM Capa Silver (Vulnerabilidades) | 1,477.85 KB | 1,230.83 KB | **-16.71 %** | **1.20x menor memoria** |
| **Consumo de Memoria** | Pico de RAM Total del Pipeline (`tracemalloc`) | Baseline sin control | 12.47 MB | Control estricto de huella | Pico contenido en ejecución completa |
| **Almacenamiento en Disco** | Tamaño Capa Silver Vulnerabilidades | 1,206,700 bytes (1.21 MB) | 279,494 bytes (0.28 MB) | **-76.84 %** | **4.32x menor tamaño** (Snappy Parquet) |
| **Almacenamiento en Disco** | Tamaño Capa Oro Series Mensuales | 98,881 bytes (98.9 KB) | 39,938 bytes (39.9 KB) | **-59.61 %** | **2.48x menor tamaño** (Snappy Parquet) |
| **Almacenamiento en Disco** | Tamaño DENUE Geoespacial Colima | 40,617 bytes (40.6 KB) | 17,387 bytes (17.4 KB) | **-57.19 %** | **2.34x menor tamaño** (Snappy Parquet) |
| **Rendimiento I/O** | Velocidad de Lectura Silver Parquet vs CSV | 69.68 ms | 27.17 ms | **+61.01 %** | **2.56x lectura más rápida** |
| **Rendimiento I/O** | Velocidad de Lectura Gold Parquet vs CSV | 12.45 ms | 8.83 ms | **+29.08 %** | **1.41x lectura más rápida** |
| **Reducción de Errores** | Tasa de Fallos No Controlados en Pipeline | 0.0 % | 0.0 % | **100 % Control** | 0 excepciones no atrapadas |
| **Reducción de Errores** | Segregación a Cuarentena sin Pérdida Silenciosa | 0 registros perdidos | 0 registros perdidos | **100 % Trazabilidad** | Cuarentena activa con Pandera |

---

## 3. Inventario del Dataset Publicado para Terceros (`data/public/`)

El conjunto de datos final se encuentra curado y listo para distribución en [`data/public/`](../../data/public/) con licencia **CC BY 4.0**:

| Archivo Publicado | Formato | Tamaño | Hash SHA-256 de Integridad | Descripción de Contenido |
| :--- | :---: | :---: | :--- | :--- |
| `observatorio_pymes_ciberseguridad_colima.csv` | CSV | 99.3 KB | `dda4e18b14ffb4ceec2d009544420d44961c791c4fe751fa0434799cfc5ddc0c` | 366 filas $\times$ 28 columnas. Series temporales mensuales (2021-2026) con CVSS, KEV, atípicos y linaje. |
| `observatorio_pymes_ciberseguridad_colima.parquet` | Parquet | 39.9 KB | `f3c6884eddfa1d6a8520b2b6e7a8afd8ce2bff19b0d255e941b8db77f8352fee` | Versión binaria columnar Snappy de series temporales (reducción del 59.61 %). |
| `observatorio_pymes_geoespacial_colima.csv` | CSV | 40.6 KB | `5db34eab163016c7bf0d0904cad20de492e3979d25f157590be47bf2e122a5d8` | 119 filas $\times$ 14 columnas. Directorio geoespacial anonimizado de PYMES químicas en Colima (Cero Datos Personales). |
| `observatorio_pymes_geoespacial_colima.parquet` | Parquet | 17.4 KB | `0da5bada5347b5c6a9ceedef9d0e4d3d75d9eca14d35aa3edf5320b0d9a43ff7` | Versión binaria columnar Snappy del directorio geoespacial (reducción del 57.19 %). |
| `observatorio_pymes_municipios_riesgo.csv` | CSV | 2.2 KB | `8807a8d77f2999c06deb922785b1886ddc334bab02087531cf77d21edf3d2194` | 10 filas $\times$ 13 columnas. Resumen municipal agregado de unidades económicas y concentración. |
| `observatorio_pymes_municipios_riesgo.parquet` | Parquet | 9.8 KB | `2919683de9f41115d915ad344ee56bd211856f86a1474f37d0119f86f5053a67` | Versión binaria columnar Snappy del resumen municipal. |
| `metadata.json` | JSON | 4.6 KB | Verificado | Catálogo estructurado de metadatos, esquemas, ventanas temporales, cobertura geográfica y licencias. |
| `LICENSE.txt` | Texto | 827 B | Verificado | Texto legal íntegro de la licencia Creative Commons Attribution 4.0 International. |

---

## 4. Lista de Cotejo Pre-Tag `e3`

- [x] **1. Optimización Medida del Pipeline:** Comparativa cuantitativa formal antes vs. después en tiempo de ejecución, uso de memoria RAM (`tracemalloc`), almacenamiento en disco (CSV vs. Parquet) y tasa de reducción de errores documentada en `data/gold/metricas_optimizacion.csv` y `metricas_optimizacion.json`.
- [x] **2. Vectorización de Transformaciones:** Reemplazo de `.apply(axis=1)` por lógica vectorizada con `np.select` en discretización de riesgo mensual (2.91x de velocidad comprobada).
- [x] **3. Caché de Esquemas Pandera:** Implementación de `@functools.lru_cache` para evitar re-compilaciones redundantes de esquemas DataFrame en tiempo de validación.
- [x] **4. Optimización de Tipos de Datos:** Rutinas de downcasting numérico (`float32`, `int16`) y tipos `category` reduciendo la huella de memoria RAM en hasta **-41.42 %**.
- [x] **5. Formato Binario Columnar (Apache Parquet):** Almacenamiento dual Snappy Parquet generando un ahorro de almacenamiento de hasta **-76.84 %** y aceleración de consultas I/O de **2.56x**.
- [x] **6. Publicación del Dataset en `data/public/`:** Datasets curados, limpios y versionados listos para consumo por terceros en formatos CSV y Parquet.
- [x] **7. Licencia Abierta:** Licencia CC BY 4.0 vinculada e incorporada formalmente en `data/public/LICENSE.txt`.
- [x] **8. Datasheet for Datasets Estandarizado:** Elaborado exhaustivamente en `docs/E3/datasheet.md` siguiendo el estándar de Gebru et al. (2021) con motivación, composición, recolección, preprocesamiento, usos recomendados y usos estrictamente prohibidos.
- [x] **9. Ficha de Entrega y Relatoría de Etapa:** Ficha técnica formal `docs/E3/ENTREGA.md` y relatoría de ingeniería `docs/relatoria-E3.md`.
- [x] **10. Pruebas Unitarias Automatizadas:** Suite completa de pruebas unitarias pasando al 100 % (`python -m unittest discover -s tests`).
- [x] **11. Bitácora PSP:** Registros actualizados en `calidad/tiempo-diego.csv` y `calidad/defectos-diego.csv`.
- [x] **12. Etiqueta git `e3`:** Creación y subida de tag anotado `e3` al repositorio remoto.
