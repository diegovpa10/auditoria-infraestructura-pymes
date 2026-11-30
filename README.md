# Observatorio de exposición digital de pymes de distribución

Proyecto integrador (Ingeniería de Datos · Informática enfocada a calidad · Análisis Estadístico), TecNM Colima.

**Idea:** Una pyme de distribución de productos químicos en Colima (anonimizada) usa tecnologías comunes (módems, cámaras IP, Windows/Office, impresoras, software contable/facturación CONTPAQi y soporte remoto). El observatorio construye series de tiempo mensuales de vulnerabilidades públicas de esas tecnologías (NIST NVD y CISA KEV), contextualiza territorialmente a los distribuidores mayoristas de agroquímicos del estado mediante **DENUE (INEGI)** y genera un diagnóstico continuo de exposición al riesgo digital.

**Limitación (explícita):** Las series describen vulnerabilidades del *parque tecnológico* y la demografía empresarial del sector, no intrusiones consumadas en redes de empresas específicas. La falta de detección de incidentes en microempresas sin departamento de TI es en sí misma un hallazgo de exposición.

---

## Estructura del Repositorio

```
config/
  grupos.json                     Configuración de grupos de tecnología, ventanas y palabras clave
src/
  bronze/                         Extractores Bronze (nvd.py, kev.py, denue.py, check_periodos.py)
  silver/                         Limpieza, diagnóstico MAR, imputación, GeoPandas y Pandera (limpieza.py, geo.py, calidad.py)
  gold/                           Series agregadas, cruce geo-tecnológico y cartografía (series.py, geo.py)
  benchmark/                      Benchmarking formal cuantitativo (benchmark_optimizacion.py)
  publish/                        Publicación curada de datasets abiertos y metadatos (publicar_dataset.py)
data/
  bronze/                         Datos crudos comprimidos (.json.gz) con metadatos (.meta.json, SHA-256)
  silver/                         Vulnerabilidades limpias y DENUE Colima anonimizado (CSV y Parquet)
  gold/                           Series mensuales, modelo reducido, métricas de optimización y linaje maestro
  public/                         Datasets curados para terceros con licencia CC BY 4.0 (CSV y Parquet)
  cuarentena/                     Registros corruptos o fuera de límites desviados por Pandera (silver y geo)
tests/                            26 pruebas unitarias simuladas: extractores, linaje, optimizaciones y dataset público
calidad/                          Bitácoras PSP (tiempo-diego.csv, defectos-diego.csv)
docs/
  reporte-final.pdf               Reporte técnico ejecutivo final compilado en ReportLab (6 páginas)
  reporte-final.md                Memoria técnica maestra completa del observatorio
  etica-datos.md                  Declaración de Ética, Legalidad, robots.txt, licencias y privacidad
  relatoria-E1.md                 Relatoría técnica de la etapa E1
  relatoria-E2.md                 Relatoría técnica de la etapa E2
  relatoria-E3.md                 Relatoría técnica de la etapa E3 (Optimización y Publicación)
  E0/                             Propuesta inicial y ficha de entrega E0
  E1/                             Ficha de entrega E1 y notebook de exploración estadística
  E2/                             Ficha de entrega E2, mapa PNG a 300 DPI y mapa interactivo HTML
  E3/                             Ficha de entrega E3 y Datasheet for Datasets estandarizado (Gebru et al.)
  E4/                             Ficha E4, guion de Pitch (7 min), Demo Day, diapositivas HTML y preguntas de jurado
.github/workflows/
  extraer.yml                     Workflow CI/CD de ejecución periódica (lunes) y manual
```

---

## Ejecución Rápida

### 1. Instalación de Dependencias
```bash
pip install -r requirements.txt
```

### 2. Pruebas Automatizadas
```bash
python -m unittest discover -s tests
```

### 3. Pipeline Completo de Datos (Bronze -> Silver -> Gold)
```bash
# Capa Bronze (Extracción cruda con metadatos)
python src/bronze/kev.py
python src/bronze/nvd.py          # Opcional: export NVD_API_KEY=... para mayor velocidad
python src/bronze/denue.py        # Opcional: export INEGI_DENUE_TOKEN=... (fallback a descarga masiva)
python src/bronze/check_periodos.py

# Capa Silver (Puertas de Calidad Pandera, MCAR/MAR, GeoPandas UTM 13N y Anonimización)
python src/silver/limpieza.py
python src/silver/geo.py

# Capa Gold (Series mensuales, reducidas, agregación municipal, mapas y linaje maestro)
python src/gold/series.py
python src/gold/geo.py

# Optimización Cuantitativa y Publicación de Datasets (E3)
python src/benchmark/benchmark_optimizacion.py
python src/publish/publicar_dataset.py
```

---

## Optimización Medida del Pipeline y Dataset Publicado (E3)

1. **Aceleración por Vectorización (`np.select`):** Transformación de variables continuas y cálculo de riesgo mensual 2.91x más veloz (reducción del 65.59 % de tiempo de cómputo en Capa Oro).
2. **Eficiencia en Memoria RAM:** Downcasting numérico y columnas categóricas (`optimizar_tipos_gold`, `optimizar_tipos_silver`) reduciendo la huella en memoria en **41.42 %** en Capa Oro y **16.71 %** en Capa Silver.
3. **Persistencia Columnar con Apache Parquet:** Almacenamiento dual Snappy Parquet con ahorros de disco de hasta **76.84 %** y aceleración en consultas analíticas I/O de **2.56x**.
4. **Dataset Curado y Ficha Técnica Estandarizada:** Publicación en `data/public/` bajo licencia abierta **Creative Commons Attribution 4.0 International (CC BY 4.0)**, catálogo de integridad `metadata.json` y ficha técnica estandarizada según Gebru et al. (CACM, 2021) en `docs/E3/datasheet.md`.

---

## Ética, Legalidad y Linaje Criptográfico (E2)

1. **Cero Datos Personales:** El observatorio cumple estrictamente con la legislación mexicana (LFPDPPP y LGPDPPSO). En la capa Silver se disocian irreversiblemente todos los nombres comerciales, razones sociales, teléfonos y correos, utilizando seudónimos neutrales (`PYME-DIST-COL-001` a `119`).
2. **Conformidad de robots.txt y Términos de Servicio:** Se auditaron empíricamente los archivos `robots.txt` de NIST, CISA e INEGI, garantizando que el 100 % del tráfico ocurre mediante endpoints REST y descargas masivas de datos abiertos expresamente permitidas.
3. **Trazabilidad 100 % Verificable:** Cada registro de la Capa Oro (`series_mensuales.csv`, `denue_municipios_colima.csv`, `exposicion_geo_tecnologica.csv`) cuenta con `id_linaje`, ruta del archivo Bronze de origen, timestamp UTC y hash SHA-256 de integridad verificable.
4. **Visualizaciones Cartográficas:** Generación de mapa formal a 300 DPI en `docs/E2/mapa_exposicion_colima.png` y mapa interactivo en `docs/E2/mapa_distribucion.html`.

---

## Demo Day, Pitch y Cierre del Proyecto (E4)

1. **Pitch Oficial de 7 Minutos:** Guion palabra por palabra estructurado minuto a minuto en `docs/E4/PITCH.md`.
2. **Presentación Interactiva:** Diapositivas en HTML5 autónomas listas para proyectar en pantalla completa en `docs/E4/diapositivas.html`.
3. **Guía de Live Demo y Preguntas de Jurado:** Paso a paso para demostración en consola en `docs/E4/demo-en-vivo.md` y matriz de defensa ante el jurado en `docs/E4/preguntas-frecuentes-jurado.md`.
4. **Reporte Técnico Ejecutivo:** Documento formal compilado en PDF de 6 páginas con manual de reproducción para terceros y modelo de sostenibilidad en `docs/reporte-final.pdf`.

Ver detalles completos en [docs/etica-datos.md](docs/etica-datos.md), [docs/E2/ENTREGA.md](docs/E2/ENTREGA.md), [docs/E3/ENTREGA.md](docs/E3/ENTREGA.md), [docs/E4/ENTREGA.md](docs/E4/ENTREGA.md) y [docs/reporte-final.pdf](docs/reporte-final.pdf).
