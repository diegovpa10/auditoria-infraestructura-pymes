# Reporte Técnico Ejecutivo y Memoria de Proyecto Integrador
## Observatorio de Ciberseguridad e Infraestructura PYME de Colima

**Autor:** Diego Vargas  
**Institución:** Tecnológico Nacional de México · Instituto Tecnológico de Colima  
**Programa:** Ingeniería en Sistemas Computacionales / Informática  
**Materia:** Proyecto Integrador (Ingeniería de Datos, Calidad de Software y Análisis Estadístico)  
**Fecha:** Noviembre de 2026  
**Versión:** 1.0.0 (Entrega Final E4)  
**Repositorio Oficial:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`  
**Licencia:** Creative Commons Attribution 4.0 International (CC BY 4.0)  

---

## 1. Resumen Ejecutivo

Las micro, pequeñas y medianas empresas (MIPYMES) constituyen el motor económico del estado de Colima, con un protagonismo determinante en la cadena agroindustrial, logística y de distribución mayorista de fertilizantes y productos químicos. No obstante, más del **79.8 % de estas empresas son microempresas de menos de cinco empleados**, caracterizadas por la carencia de departamentos de tecnologías de la información (TI) y la inexistencia de mecanismos de telemetría o detección perimetral. Esta condición genera una **falsa sensación de seguridad**: las empresas asumen que no son blanco de ataques cibernéticos simplemente porque carecen de la capacidad técnica para detectarlos.

Para mitigar esta vulnerabilidad estructural, se diseñó, construyó y optimizó el **Observatorio de Ciberseguridad e Infraestructura PYME de Colima**, una plataforma de ingeniería de datos integral basada en la arquitectura **Medallion (Bronze $\rightarrow$ Silver $\rightarrow$ Gold $\rightarrow$ Public)**. 

### Logros Principales del Proyecto:
1. **Integración Multifuente Especializada:** Ingesta automatizada de la base nacional de vulnerabilidades del NIST (**NVD**), el catálogo de exploits activos y ransomware de la Agencia de Ciberseguridad de EE.UU. (**CISA KEV**) y el Directorio Estadístico Nacional de Unidades Económicas (**DENUE de INEGI**).
2. **Gobernanza Ética y Cero Datos Personales:** Conformidad total con la Ley Federal de Protección de Datos Personales (LFPDPPP) mediante seudonimización determinista irreversible de 119 unidades agroquímicas (`PYME-DIST-COL-XXX`) y auditoría empírica de términos de servicio y archivos `robots.txt`.
3. **Calidad Declarativa y Cuarentena:** Implementación de esquemas formales con **Pandera** en modo perezoso (`lazy=True`), garantizando que ningún registro anómalo sea eliminado en silencio, sino desviado a cuarentena forense.
4. **Linaje Criptográfico Total:** 100 % de los registros en la Capa Oro son rastreables hasta su origen en la Capa Bronce mediante identificadores SHA-256 inmutables y catálogos de auditoría.
5. **Optimización de Producción (E3):** Aceleración de cómputo de **3.54x (+65.6 %)** mediante vectorización con `np.select`, reducción de memoria RAM en **-41.4 %** (pico total contenido en 12.47 MB con `tracemalloc`) y adopción de almacenamiento columnar en **Apache Parquet Snappy** con ahorros de disco del **-76.8 %** y lectura I/O **2.56x más rápida**.
6. **Publicación Abierta y Datasheet:** Conjuntos de datos curados publicados en formatos duales CSV y Parquet en `data/public/` bajo licencia **CC BY 4.0**, con catálogo `metadata.json` y una ficha técnica estandarizada según **Gebru et al. (ACM, 2021)**.
7. **Sostenibilidad:** Modelo de negocio B2B y B2G diseñado para transferir valor a cámaras empresariales (CANACINTRA, COPARMEX), aseguradoras de ciber-riesgo y entidades gubernamentales.

---

## 2. Marco Teórico y Arquitectura del Sistema

### 2.1 El Paradigma de la Arquitectura Medallion
El observatorio organiza el flujo de información en cuatro etapas progresivas de refinamiento:

```
[Fuentes Externas]
  NIST NVD (REST v2.0) ──┐
  CISA KEV (JSON Feed)  ──┼──> [CAPA BRONCE (Raw Data)]
  INEGI DENUE (API/Zip) ──┘        .json.gz + .meta.json (SHA-256)
                                              │
                                              ▼
                                   [CAPA SILVER (Refinada)]
                                     - Pandera Quality Gate
                                     - Cuarentena de Anomalías
                                     - Imputación MAR Justificada
                                     - GeoPandas (UTM 13N métrico)
                                     - Cero Datos Personales
                                              │
                                              ▼
                                   [CAPA ORO (Analítica)]
                                     - Series Temporales (2021-2026)
                                     - Tratamiento Atípicos (IQR/MAD)
                                     - Normalización Min-Max & Z-Score
                                     - 100 % Linaje Criptográfico
                                              │
                                              ▼
                                   [CAPA PÚBLICA (Public)]
                                     - Formato Dual: CSV & Parquet
                                     - Licencia Abierta CC BY 4.0
                                     - Metadatos metadata.json
                                     - Datasheet for Datasets (ACM)
```

1. **Capa Bronce (`data/bronze/`):** Almacena las cargas útiles crudas en archivos JSON comprimidos con gzip (`.json.gz`), asociadas a archivos complementarios de metadatos (`.meta.json`) que registran la marca temporal UTC de descarga, parámetros de consulta y firma criptográfica SHA-256.
2. **Capa Silver (`data/silver/`):** Aplica limpieza estructural, tipado riguroso, deduplicación por fecha de última modificación, análisis estadístico de faltantes (MCAR/MAR), imputación condicional por grupo tecnológico, enriquecimiento geoespacial con GeoPandas (proyección WGS84 $\rightarrow$ UTM Zona 13N) y minimización de privacidad (Cero Datos Personales). Todo registro que incumpla los esquemas de Pandera se transfiere a `data/cuarentena/`.
3. **Capa Oro (`data/gold/`):** Agrega la información en mallas mensuales completas por familia tecnológica y resúmenes municipales, detectando atípicos mediante el rango intercuartílico (IQR) y desviación absoluta de la mediana (MAD), aplicando Winsorización en umbral superior y escalamiento Min-Max y Z-Score. Incorpora el linaje criptográfico total.
4. **Capa Pública (`data/public/`):** Expone los datasets finales para consumo abierto por parte de terceros, asegurando interoperabilidad en CSV y rendimiento en Apache Parquet.

---

## 3. Manual de Reproducción y Operación para Terceros

Esta sección proporciona las instrucciones exactas para que cualquier ingeniero de datos o investigador pueda clonar, reproducir y operar el observatorio de manera autónoma.

### 3.1 Requisitos del Sistema
* **Sistema Operativo:** Windows 10/11, Linux (Ubuntu 20.04+) o macOS.
* **Intérprete:** Python 3.10 o superior (validado en Python 3.12 y 3.14).
* **Gestor de paquetes:** `pip` actualizado.
* **Espacio en disco:** ~500 MB para histórico completo de paquetes comprimidos y datasets.
* **Memoria RAM:** Mínimo 2 GB (el pipeline completo consume un pico de 12.47 MB).

### 3.2 Instalación de Dependencias
Clonar el repositorio e instalar las dependencias requeridas:
```bash
git clone https://github.com/diegovpa10/auditoria-infraestructura-pymes.git
cd auditoria-infraestructura-pymes
pip install -r requirements.txt
```

Las dependencias principales especificadas en `requirements.txt` son:
* `pandas` & `numpy`: Transformación y cálculo vectorial matricial.
* `pandera`: Definición de contratos y puertas de calidad automática de esquemas.
* `geopandas` & `shapely`: Análisis espacial, proyecciones cartográficas y distancias.
* `matplotlib`: Generación de mapas cartográficos de alta resolución (300 DPI).
* `pyarrow`: Motor de lectura y escritura columnar para Apache Parquet.
* `scipy`: Pruebas de hipótesis estadísticas y diagnóstico de datos faltantes.
* `reportlab`: Compilación de documentación y reportes ejecutivos en PDF.
* `requests`: Consumo de APIs REST con reintentos exponenciales.

### 3.3 Configuración de Variables de Entorno (Opcional)
El observatorio opera de manera completamente autónoma sin necesidad de credenciales obligatorias. Sin embargo, para entornos de producción con altas tasas de refresco, se admiten las siguientes variables opcionales:
```bash
# Opcional: Aumenta la cuota de peticiones por minuto en la API de NVD (NIST)
export NVD_API_KEY="tu-api-key-de-nvd"

# Opcional: Permite consultas en tiempo real a la API REST de INEGI DENUE
export INEGI_DENUE_TOKEN="tu-token-inegi"
```
*Si no se proporcionan tokens, el sistema utiliza el mecanismo de espera adaptativo en NVD y la descarga masiva oficial por estado de INEGI (`denue_06_csv.zip`), garantizando 100 % de reproducibilidad.*

### 3.4 Ejecución Integral del Pipeline
Para ejecutar todas las capas del observatorio en secuencia:

```bash
# 1. Ejecutar Suite de Pruebas Unitarias (26 tests sin tocar la red)
python -m unittest discover -s tests

# 2. Ingesta Capa Bronce (Extracción Cruda)
python src/bronze/kev.py
python src/bronze/nvd.py
python src/bronze/denue.py
python src/bronze/check_periodos.py

# 3. Procesamiento Capa Silver (Calidad Pandera, GeoPandas y Anonimización)
python src/silver/limpieza.py
python src/silver/geo.py

# 4. Construcción Capa Oro (Series Mensuales, Mapas y Linaje Criptográfico)
python src/gold/series.py
python src/gold/geo.py

# 5. Ejecución de Benchmarks Cuantitativos de Rendimiento
python src/benchmark/benchmark_optimizacion.py

# 6. Publicación Curada de Datasets Abiertos para Terceros
python src/publish/publicar_dataset.py
```

### 3.5 Operación Automatizada con CI/CD (GitHub Actions)
El repositorio incorpora el flujo desatendido `.github/workflows/extraer.yml`. Este pipeline se dispara automáticamente todos los **lunes a las 12:00 UTC (06:00 horas tiempo de Colima)** o de forma manual mediante `workflow_dispatch`. Realiza la prueba de integridad, descarga las novedades de la semana, ejecuta la puerta de calidad Pandera, recalcula las series Gold y hace commit de los datos actualizados a la rama `main`.

---

## 4. Gobernanza, Ética y Legalidad de los Datos

El observatorio se rige bajo los principios de transparencia, responsabilidad y proporcionalidad documentados en `docs/etica-datos.md`:

### 4.1 Principio de "Cero Datos Personales"
En cumplimiento estricto con la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) y la Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados (LGPDPPSO):
* Se eliminaron de forma permanente e irreversible todos los nombres comerciales (`nom_estab`), razones sociales (`raz_social`), números de teléfono, correos electrónicos y domicilios particulares.
* Cada unidad económica recibió un identificador seudonimizado determinista (`PYME-DIST-COL-001` a `119`).
* Las coordenadas geográficas representan ubicaciones de actividad económica formal extraídas del DENUE, desvinculadas de cualquier persona física.

### 4.2 Cumplimiento de Robots.txt y Términos de Servicio
Se realizó una inspección empírica de las directivas `robots.txt` en los servidores oficiales:
* **NIST NVD (`https://services.nvd.nist.gov`):** La API REST v2.0 está explícitamente autorizada para consumo automatizado conforme a la política gubernamental de datos abiertos de EE.UU. (Dominio Público).
* **CISA KEV (`https://www.cisa.gov`):** El feed JSON de vulnerabilidades explotadas se publica con licencia de Dominio Público bajo la directiva Binding Operational Directive (BOD) 22-01.
* **INEGI DENUE (`https://www.inegi.org.mx`):** Las consultas se apegan a los Términos de Libre Uso de la Información del INEGI, que autoriza expresamente la descarga, procesamiento y publicación de derivados no comerciales.

### 4.3 Mitigación de Sesgos Estadísticos
El diseño del pipeline mitiga deliberadamente cinco sesgos fundamentales:
1. **Sesgo de Notificación:** Reconocimiento explícito de que NVD mide vulnerabilidades públicas de tecnologías comerciales, no intrusiones privadas en empresas específicas.
2. **Sesgo de Atrición:** Imputación por mediana estratificada tras diagnosticar formalmente que los valores faltantes de CVSS son de tipo MAR (Missing at Random) vinculados al estatus `vuln_status`.
3. **Sesgo de Supervivencia:** Mapeo de la variable `en_kev` y `conteo_ransomware` para diferenciar fallas teóricas de aquellas empleadas en ataques extorsivos reales.
4. **Sesgo Geográfico:** Ponderación municipal para evitar sobredimensionar la capital y visibilizar la alta concentración agroquímica en Tecomán y Manzanillo.
5. **Sesgo Temporal:** Preservación de una malla continua mensual (noviembre 2021 a noviembre 2026), evitando meses truncos o huecos temporales en los modelos.

---

## 5. Resultados Analíticos y Hallazgos de Ingeniería

### 5.1 Universo de Vulnerabilidades Identificadas
A través de las 6 familias tecnológicas representativas de la pyme observada, se consolidaron **2,019 vulnerabilidades únicas**:
* **Infraestructura de Red (Módems y Cámaras IP):** Concentran la mayor proporción de vulnerabilidades críticas con vector de ataque remoto (`NETWORK`) y presencia en CISA KEV con armamento en campañas activas de ransomware.
* **Puestos de Trabajo (Windows/Office e Impresoras HP):** Mayor volumen absoluto de CVEs, con alta tasa de parches mensuales pero exposición severa a ejecución remota de código (RCE).
* **Operación de Negocio (CONTPAQi y Soporte Remoto AnyDesk/TeamViewer):** Menor volumen relativo de CVEs públicos, pero con impacto crítico debido al acceso a bases de datos fiscales y control total del escritorio.

### 5.2 Caracterización Territorial del Sector Químico en Colima
El análisis espacial sobre los 119 establecimientos de DENUE reveló que:
* **Tecomán** lidera la concentración estatal con **40 establecimientos (33.61 %)**, derivado de su posición como polo agrícola del valle costero.
* **Colima capital** ocupa el segundo lugar con **27 establecimientos (22.69 %)** como centro de gestión comercial y logística regional.
* **Manzanillo**, como principal puerto comercial de México, alberga **13 establecimientos (10.92 %)** clave en la importación de insumos agroquímicos.
* La **distancia media métrica** calculada con GeoPandas (UTM 13N) al centro neurálgico de la capital fue de **24.31 km**, variando desde 0.5 km en Colima hasta 49.8 km en los límites de Manzanillo.

### 5.3 Sistema de Linaje Criptográfico Total
Se verificó que el **100 % de los registros de la Capa Oro** poseen trazabilidad demostrable:
$$\text{id\_linaje} = \text{SHA-256}(\text{grupo} \parallel \text{periodo} \parallel \text{sha256\_bronce})[:16]$$
La tabla granular `data/gold/trazabilidad_cve_oro.csv` mapea cada vulnerabilidad con su paquete `.json.gz` crudo, permitiendo auditar el historial de cada cifra ante cualquier entidad regulatoria.

---

## 6. Optimización Cuantitativa del Pipeline (E3)

La etapa E3 transformó un pipeline funcional en un sistema de procesamiento de alto rendimiento mediante optimizaciones rigurosamente medidas en `src/benchmark/benchmark_optimizacion.py`:

| Dimensión Evaluada | Métrica Medida | Línea Base (Antes) | Optimizado (Después) | Impacto / Factor de Mejora |
| :--- | :--- | :---: | :---: | :---: |
| **Tiempo de Cómputo** | Discretización Riesgo Gold | 13.12 ms | 3.71 ms | **+65.59 % más veloz (3.54x)** |
| **Memoria RAM** | Huella Capa Oro (Series) | 139.43 KB | 81.68 KB | **-41.42 % de memoria** |
| **Memoria RAM** | Huella Capa Silver | 1,477.85 KB | 1,230.83 KB | **-16.71 % de memoria** |
| **Memoria RAM** | Pico Global del Pipeline | Variable | 12.47 MB | **Pico estrictamente controlado** |
| **Almacenamiento** | Silver Vulnerabilidades | 1.21 MB (CSV) | 279.5 KB (Parquet) | **-76.84 % en disco (4.32x)** |
| **Almacenamiento** | Gold Series Mensuales | 98.9 KB (CSV) | 39.9 KB (Parquet) | **-59.61 % en disco (2.48x)** |
| **Almacenamiento** | DENUE Geoespacial | 40.6 KB (CSV) | 17.4 KB (Parquet) | **-57.19 % en disco (2.34x)** |
| **Rendimiento I/O** | Lectura Silver (ms) | 69.68 ms | 27.17 ms | **2.56x más rápida** |
| **Calidad y Errores** | Tasa de Fallos no Controlados | 0.0 % | 0.0 % | **0 errores / 100 % control** |

---

## 7. Publicación Abierta y Datasheet for Datasets

En cumplimiento del estándar de Gebru et al. (Communications of the ACM, 2021), los datos se publicaron en `data/public/` bajo licencia **Creative Commons Attribution 4.0 International (CC BY 4.0)**:
* **`observatorio_pymes_ciberseguridad_colima.csv` y `.parquet`:** 366 filas con series temporales mensuales y linaje.
* **`observatorio_pymes_geoespacial_colima.csv` y `.parquet`:** 119 unidades económicas anonimizadas en los 10 municipios.
* **`observatorio_pymes_municipios_riesgo.csv` y `.parquet`:** 10 filas agregadas a nivel municipal.
* **`metadata.json`:** Catálogo estructurado con especificaciones de variables y firmas SHA-256 de integridad.
* **`docs/E3/datasheet.md`:** Ficha técnica completa documentando motivación, composición, proceso de recolección, preprocesamiento y casos de uso recomendados frente a usos estrictamente prohibidos (prohibido para scoring crediticio punitivo, atribución de culpas o ataques dirigidos).

---

## 8. Modelo de Negocio y Sostenibilidad Financiera

Un observatorio de datos solo perdura si genera valor tangible para sus grupos de interés y cuenta con un mecanismo sostenible de financiamiento:

### 8.1 Propuesta de Valor
Transformar datos públicos masivos y desarticulados de ciberseguridad en **inteligencia táctica accionable** adaptada al contexto operativo y geográfico de las PYMES de la región occidente.

### 8.2 Segmentos de Clientes y Vías de Monetización
1. **Convenios B2B con Cámaras Industriales (CANACINTRA, COPARMEX, CCE Colima):**
   - *Servicio:* Emisión de boletines mensuales de alerta temprana sobre dispositivos y versiones críticas expuestas en la región.
   - *Modelo:* Membresía anual institucional financiada por las cámaras para beneficio de sus agremiados.
2. **Proveedores de Servicios de Internet (ISPs Regionales):**
   - *Servicio:* Auditoría agregada de marcas de módems residenciales asignados a cuentas corporativas para campañas proactivas de actualización de firmware.
   - *Modelo:* Contratos de consultoría técnica preventiva.
3. **Sector Asegurador y Entidades Financieras:**
   - *Servicio:* Provisión de índices actuariales de ciber-riesgo regional y sectorial para el diseño de pólizas de ciberseguro accesibles a pequeñas empresas.
   - *Modelo:* Venta de suscripción a la API de datos estructurados de Capa Oro.
4. **Fondos de Ciencia Aplicada y Políticas Públicas (Gobierno Estatal / CONAHCYT):**
   - *Servicio:* Tablero de control de resiliencia digital de cadenas agroindustriales críticas para la Secretaría de Desarrollo Económico.
   - *Modelo:* Fondos de coinversión para proyectos de impacto social y económico regional.

### 8.3 Estructura de Costos Operativos
* **Costo Marginal Casi Nulo:** La infraestructura de ingesta opera de forma serverless en GitHub Actions (nivel gratuito para repositorios abiertos).
* **Almacenamiento Optimizado:** Gracias a Apache Parquet Snappy, el volumen total de datos del observatorio no supera los 5 MB, permitiendo distribución sin costos de hosting dedicados.
* **Inversión Principal:** Mantenimiento metodológico, actualización de taxónomos tecnológicos y auditoría continua de calidad.

---

## 9. Relatoría Final de Aprendizaje y Conclusiones

### 9.1 Competencias Profesionales Desarrolladas
A lo largo de las etapas E0 a E4, el proyecto permitió integrar y consolidar competencias de alto nivel en ingeniería de datos y calidad de software:
* **Pensamiento Arquitectural:** Pasar del script monolítico de scraping a una arquitectura Medallion desacoplada, reproducible y resiliente a cambios externos.
* **Calidad Declarativa con Pandera:** Adoptar el paradigma de validación explícita de contratos de datos y segregación a cuarentena en lugar de limpiezas permisivas no documentadas.
* **Ingeniería de Rendimiento y Profiling:** Entender a bajo nivel los costos computacionales de la iteración en Pandas frente a la vectorización matricial en NumPy y la compresión columnar en Parquet.
* **Ética Aplicada a la Tecnología:** Interiorizar que la privacidad no es un anexo documental, sino un requisito no funcional que debe modelarse desde la arquitectura mediante la disociación determinista y la minimización de datos.

### 9.2 Conclusión
El Observatorio de Ciberseguridad e Infraestructura PYME demuestra que es posible proteger la economía regional mediante la ingeniería de datos rigurosa y ética. Proporciona una plataforma viva, completamente automatizada y lista para escalar hacia modelos predictivos avanzados, salvaguardando a las pequeñas empresas que alimentan y sostienen al estado de Colima.
