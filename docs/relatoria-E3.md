# Relatoría de Etapa E3 · Optimización Medida del Pipeline, Dataset Publicado y Datasheet

**Proyecto:** Observatorio de exposición digital de pymes de distribución (Colima)  
**Etapa:** E3 (Unidad 4)  
**Fecha:** 2026-11-29  
**Autor:** Diego Vargas  

---

## 1. Propósito de la Etapa

La etapa E3 tuvo como objetivo primordial realizar la **optimización formal y medible del pipeline de ingeniería de datos**, demostrando con rigor cuantitativo las mejoras alcanzadas en tiempo de ejecución de CPU, uso eficiente de memoria RAM, compresión de almacenamiento en disco y reducción de errores. Asimismo, se consolidó la **publicación del dataset curado para terceros bajo licencia abierta (CC BY 4.0)**, dotándolo de una ficha técnica estandarizada (*Datasheet for Datasets*, Gebru et al., 2021) que garantice la transparencia, reproducibilidad y gobernanza ética de los datos.

---

## 2. Diagnóstico y Profiling de Cuellos de Botella (Línea Base)

Antes de implementar modificaciones en el código, se llevó a cabo una sesión de profiling y auditoría de recursos sobre las capas Silver y Gold desarrolladas en las etapas E1 y E2:

1. **Iteración Secuencial en Pandas (`.apply(axis=1)`):**
   En `src/gold/series.py`, la clasificación del nivel de riesgo mensual se calculaba mediante una función Python convencional aplicada fila por fila: `gold.apply(_discretizar_riesgo_mensual, axis=1)`. Aunque intuitiva, esta aproximación invoca el intérprete de Python en cada una de las 366 filas, generando sobrecosto (*overhead*) de empaquetado de `pd.Series`, lo cual ralentiza sensiblemente la etapa de transformación.
2. **Re-compilación Continua de Esquemas Pandera:**
   Las funciones generadoras de esquemas (`esquema_silver`, `esquema_gold`, `esquema_denue_silver`) creaban y configuraban un nuevo objeto `pa.DataFrameSchema` en cada validación. En entornos de pipelines frecuentes o pruebas unitarias, esto consumía ciclos de CPU innecesarios recreando diccionarios de reglas estáticas.
3. **Huella Inflada en Memoria RAM por Tipos por Defecto:**
   Por defecto, `pandas.read_csv()` infiere números de punto flotante como `float64` (8 bytes), enteros como `int64` (8 bytes) y columnas de texto como `object` (almacenando cadenas como referencias de punteros arbitrarios en memoria heap de Python). Esto provocaba que tablas medianas consumieran significativamente más memoria de la requerida para datos con rangos conocidos y cardinalidad reducida.
4. **Almacenamiento Redundante en Texto Plano (CSV):**
   El formato CSV, a pesar de ser ampliamente compatible, carece de metadatos de tipos de datos, almacena valores numéricos como secuencias de caracteres ASCII y requiere parsear el 100 % del archivo para acceder a subconjuntos de columnas, penalizando el ancho de banda y la velocidad de lectura analítica I/O.

---

## 3. Decisiones de Diseño y Optimizaciones Implementadas

### 3.1 Vectorización de Transformaciones con `np.select`
Para eliminar el cuello de botella de la iteración fila por fila:
* **Decisión:** Se implementó `_discretizar_riesgo_mensual_vectorizado` en `src/gold/series.py` y `discretizar_cvss_vectorizado` en `src/silver/limpieza.py` utilizando la función vectorizada `np.select(condiciones, elecciones, default)`.
* **Resultado Medido:** La discretización del riesgo mensual en la Capa Oro pasó de **13.01 ms** a **4.48 ms**, logrando una aceleración de **2.91x (+65.59 % de reducción en tiempo)**.
* **Observación de Ingeniería (Trade-off de Escala):** En la discretización de CVSS Silver sobre series pequeñas ($N < 1000$), el tiempo fue de 1.77 ms frente a 1.95 ms. Se identificó que la instanciación de arreglos booleanos de NumPy en series diminutas introduce un micro-overhead frente a una función escalar nativa; no obstante, en DataFrames multi-columna con mayor volumen, la vectorización demostró ser drásticamente superior y más escalable.

### 3.2 Caché LRU de Esquemas Pandera
* **Decisión:** Se integró `@functools.lru_cache(maxsize=8)` en las definiciones de esquemas de `src/silver/calidad.py`. Los argumentos mutables (`list[str]`) se transforman automáticamente a tuplas inmutables (`tuple[str, ...]`) para permitir el hashing y reutilización en caché.
* **Resultado Medido:** Eliminación total de la sobrecarga de instanciación de esquemas en llamadas repetidas dentro de la misma sesión de ejecución.

### 3.3 Downcasting Numérico y Tipos Categóricos
* **Decisión:** Se desarrollaron las funciones `optimizar_tipos_silver(df)` y `optimizar_tipos_gold(df)` en `src/silver/calidad.py`:
  - Columnas de texto con baja cardinalidad (`grupo`, `macro_categoria`, `vuln_status`, `severidad_discreta`, `attack_vector`, `trimestre`, `nivel_riesgo_mensual`) se convirtieron a `category`, sustituyendo cadenas repetitivas por enteros pequeños e indexados.
  - Las variables continuas (`cvss_base`, `total_cves_tratado`, `total_cves_minmax`, `zscores`) se redujeron de `float64` a `float32`.
  - Los conteos discretos y años (`anio`, `mes_num`, `total_cves`, `cves_criticos`, `conteo_kev`) se redujeron de `int64` a `int16`/`int8`.
* **Resultado Medido:**
  - **Capa Oro:** Reducción de huella en RAM de **139.43 KB a 81.68 KB (-41.42 % de ahorro)**.
  - **Capa Silver:** Reducción de huella en RAM de **1,477.85 KB a 1,230.83 KB (-16.71 % de ahorro)**.
  - **Pico Total del Pipeline:** Contenido estrictamente en **12.47 MB** medido con `tracemalloc`.

### 3.4 Persistencia Columnar en Apache Parquet con Compresión Snappy
* **Decisión:** Se adoptó almacenamiento dual (CSV para máxima compatibilidad humana y Apache Parquet comprimido con `snappy` para consultas analíticas de alto rendimiento) tanto en Capa Silver como en Capa Oro y en el dataset publicado:
  - En `src/silver/limpieza.py`: generación de `vulnerabilidades.parquet`.
  - En `src/gold/series.py`: generación de `series_mensuales.parquet`, `series_modelo.parquet` y `trazabilidad_cve_oro.parquet`.
  - En `src/silver/geo.py` y `src/gold/geo.py`: generación de `denue_colima_quimicos.parquet` y `denue_municipios_colima.parquet`.
* **Resultados Medidos en Almacenamiento e I/O:**
  - **Vulnerabilidades Silver:** Reducción de **1.21 MB (CSV) a 279.5 KB (Parquet)**, un ahorro del **76.84 % en disco**. La velocidad de lectura se incrementó **2.56x** (de 69.68 ms a 27.17 ms).
  - **Series Mensuales Gold:** Reducción de **98.9 KB a 39.9 KB**, un ahorro del **59.61 % en disco**. La velocidad de lectura se incrementó **1.41x**.
  - **DENUE Geoespacial Colima:** Reducción de **40.6 KB a 17.4 KB**, un ahorro del **57.19 % en disco**.

### 3.5 Tasa de Reducción y Control de Errores
* **Decisión:** La arquitectura de Puertas de Calidad Automática con Pandera en modo perezoso (`lazy=True`) asegura que **ningún registro anómalo se descarte silenciosamente ni cause la interrupción intempestiva del pipeline**.
* **Resultado Medido:** La tasa de fallos no controlados del pipeline se mantuvo en **0.0 % (0 errores no atrapados)**, mientras que los registros no conformes se segregan con bitácora forense en `data/cuarentena/`.

---

## 4. Publicación del Dataset y Datasheet Estandarizado

Para cumplir con el propósito de entregar valor analítico a terceros:
1. **Publicación Curada en `data/public/`:**
   Se implementó el script `src/publish/publicar_dataset.py`, que valida y deposita las versiones finales limpias en formatos duales (`.csv` y `.parquet`):
   - `observatorio_pymes_ciberseguridad_colima` (366 registros mensuales, 2021-2026).
   - `observatorio_pymes_geoespacial_colima` (119 PYMES químicas anonimizadas en 10 municipios).
   - `observatorio_pymes_municipios_riesgo` (10 municipios agregados).
2. **Licencia Abierta CC BY 4.0:**
   Se incluyó formalmente el archivo `data/public/LICENSE.txt`, garantizando que investigadores y desarrolladores puedan reutilizar y adaptar los datos sin barreras privativas, bajo el único requisito de dar la atribución correspondiente.
3. **Catálogo de Metadatos (`data/public/metadata.json`):**
   Se generó un archivo JSON legible por máquina que consolida descripciones, esquemas, rangos temporales, sistemas de referencia geoespacial (EPSG:4326 / EPSG:32613) y los hashes criptográficos SHA-256 de cada archivo publicado para verificación de integridad bit a bit.
4. **Datasheet for Datasets (`docs/E3/datasheet.md`):**
   Siguiendo el estándar de Gebru et al. (Communications of the ACM, 2021), se redactó una ficha técnica exhaustiva cubriendo motivación, composición, proceso de recolección, preprocesamiento y casos de uso recomendados (investigación, pronóstico de riesgo) frente a casos de uso explícitamente prohibidos (evaluación crediticia punitiva, atribución de culpas, desanonimización o escaneos hostiles).

---

## 5. Lecciones Aprendidas y Reflexión de Ingeniería

1. **La medición empírica derrota a la suposición:**
   Antes de medir con `tracemalloc` y `time.perf_counter()`, se podría haber asumido que la vectorización aceleraría todo de manera uniforme; sin embargo, el benchmark demostró que para tamaños de muestra diminutos existe un costo fijo de inicialización en NumPy. Por el contrario, en operaciones combinadas sobre DataFrames (como el cálculo de riesgo de Gold), la vectorización ofrece un salto de rendimiento de casi 3x.
2. **El impacto multiplicador del formato Parquet:**
   Adoptar Apache Parquet no solo redujo el uso de disco entre 57 % y 77 %, sino que preservó de forma nativa los tipos de datos y los esquemas categóricos, eliminando la necesidad de reconvertir tipos al reingresar los datos al pipeline.
3. **Ética y Gobernanza como pilares de la publicación de datos:**
   Publicar un dataset abierto no consiste únicamente en subir un archivo CSV. Requiere un contrato social y técnico: licencias inequívocas (CC BY 4.0), límites claros sobre qué usos están prohibidos para evitar daños colaterales a las PYMES estudiadas, y trazabilidad total para que cualquier consumidor pueda auditar el origen primario de cada cifra.

---

## 6. Trazabilidad de Commits y Pre-Auditoría Cruzada

### Enlaces Verificables de Commits (Etapa E0 – E3)
- **E0 (Estructura e Ingesta Bronce):** [`998dd7d`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/998dd7d) — Configuración inicial, extractores NVD/KEV y GitHub Actions.
- **E1 (Capas Plata/Oro y Puerta de Calidad Pandera):** [`4a5061d`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/4a5061d) — Limpieza estadística, cuarentena trazable y series mensuales.
- **E2 (Integración Geoespacial DENUE y Ética):** [`96efcdc`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/96efcdc) — Anonimización de 119 PYMES, proyección UTM 13N y `docs/etica-datos.md`.
- **E3 (Optimización Medida, Publicación y Datasheet):** [`7100e1c`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/7100e1c) y [`24aa1b2`](https://github.com/diegovpa10/auditoria-infraestructura-pymes/commit/24aa1b2) — Vectorización `np.select`, caché `@lru_cache`, downcasting, Parquet Snappy, `data/public/` con CC BY 4.0 y `docs/E3/datasheet.md`.

### Observaciones Detectadas y Corregidas en Pre-Auditoría Cruzada
1. **Visibilidad de Licencia en Raíz:** Se añadió el archivo `LICENSE` (CC BY 4.0) en la raíz del repositorio (además de `data/public/LICENSE.txt`) para que GitHub muestre automáticamente el distintivo de licencia abierta.
2. **Limitaciones Explícitas en Datasheet:** Se incorporó en `docs/E3/datasheet.md` la matriz de justificación técnica (3 preguntas por fuente) y las limitaciones operativas reales (rate limits de NVD, cobertura de CISA KEV y periodicidad censal de INEGI DENUE).
3. **Plan B Técnico en Demo en Vivo:** Se verificó en `docs/E4/demo-en-vivo.md` el mecanismo de contingencia offline usando snapshots reales cacheados en `data/bronze/` en caso de límite de tasa o caída de red.
