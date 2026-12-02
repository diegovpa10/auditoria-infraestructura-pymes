# Guía de Demostración en Vivo (Live Demo) · Demo Day
## Paso a Paso para la Presentación ante el Jurado

Esta guía describe con exactitud la secuencia de acciones, comandos y pantallas que Diego Vargas debe proyectar durante los **75 segundos de la demostración en vivo** (minuto 2:15 a 3:30 del Pitch).

---

### Preparación Previa (10 minutos antes del Pitch)

1. **Abrir Visual Studio Code:**
   - Abrir la carpeta raíz: `C:\Dev2\observatorio-pymes\observatorio-pymes`.
   - Abrir una terminal integrada de PowerShell (`Ctrl + ~`).
   - Tener abiertas las pestañas clave en el editor para mostrarlas si el jurado lo solicita:
     * `src/benchmark/benchmark_optimizacion.py`
     * `docs/E3/datasheet.md`
     * `data/gold/metricas_optimizacion.csv`
2. **Abrir el Navegador Web (Chrome o Edge):**
   - Abrir en una pestaña el archivo local: `docs/E2/mapa_distribucion.html` (o `file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/E2/mapa_distribucion.html`).
   - Abrir en otra pestaña las diapositivas de la presentación: `docs/E4/diapositivas.html`.
   - Abrir en una tercera pestaña el repositorio público de GitHub: `https://github.com/diegovpa10/auditoria-infraestructura-pymes`.

---

### Secuencia del Live Demo en Vivo (Minuto 2:15 – 3:30)

#### Paso 1: Ejecución del Pipeline y Benchmark en Tiempo Real (30 segundos)
En la terminal integrada de VS Code, ejecutar:
```bash
python src/benchmark/benchmark_optimizacion.py
```

* **Qué verá el jurado:**
  1. Ejecución del pipeline integral Silver y Gold en consola en menos de 15 segundos.
  2. Puerta de Calidad Pandera reportando: `0 en cuarentena, 0 errores`.
  3. Cálculo de benchmarking en tiempo real:
     ```text
     === Ejecutando Benchmark Formal de Optimización E3 ===
     [*] Pipeline Integral: ~13s, RAM pico=12.47 MB, Errores=0
     [1/4] Discretización CVSS: 100% paridad algorítmica
     [2/4] Discretización Riesgo Gold: 3.54x más rápida (13.1ms -> 3.7ms)
     [3/4] Memoria Gold: -41.42% (139 KB -> 81 KB)
     [4/4] Almacenamiento Silver: -76.84% en disco (Parquet vs CSV)
     ```
* **Qué decir:**
  > *"Observen en la consola: el pipeline completo de datos ejecuta la ingesta, validación estricta y cálculo de linaje criptográfico. El pico de memoria se mantiene estrictamente en 12.4 MB y la tasa de fallos no controlados es cero."*

---

#### Paso 2: Demostración del Mapa Cartográfico Interactivo (30 segundos)
Cambiar a la ventana del navegador con `Alt + Tab` y mostrar `docs/E2/mapa_distribucion.html`:

* **Acción en pantalla:**
  1. Mostrar el mapa de calor con los 10 municipios de Colima.
  2. Hacer zoom sobre el municipio con mayor concentración: **Tecomán** (40 establecimientos) y **Colima** (27 establecimientos).
  3. Hacer clic sobre un marcador de punto individual (círculo azul o naranja).
  4. Mostrar el tooltip emergente:
     - `ID: PYME-DIST-COL-042`
     - `Actividad: Comercio al por mayor de fertilizantes y plaguicidas`
     - `Estrato: 0 a 5 personas`
     - `Distancia a Capital: 43.2 km`
* **Qué decir:**
  > *"Aquí vemos las 119 unidades agroquímicas de Colima. Cada marcador respeta de manera inviolable la política de Cero Datos Personales: nombres y razones sociales fueron disociados en identificadores neutrales. Cruzamos las coordenadas con GeoPandas para calcular la distancia real en kilómetros mediante proyección UTM 13N."*

---

#### Paso 3: Demostración de Almacenamiento Columnar Parquet y Datos Públicos (15 segundos)
En VS Code, desplegar el explorador de archivos en la carpeta `data/public/`:

* **Acción en pantalla:**
  1. Señalar los archivos duales: `observatorio_pymes_ciberseguridad_colima.csv` y `.parquet`.
  2. Abrir brevemente `data/public/metadata.json` y señalar la licencia `CC-BY-4.0` y los hashes `sha256`.
* **Qué decir:**
  > *"Todos los datasets curados están listos para que cualquier investigador o empresa los consuma en CSV o Apache Parquet bajo licencia abierta CC-BY-4.0 con verificación criptográfica SHA-256."*

---

### Plan de Contingencia (Por si ocurre algún imprevisto)

* **¿Se va el internet o falla/limita una API externa durante el Demo Day?**
  - **Plan B Técnico:** El observatorio opera 100 % localmente a partir de los snapshots reales cacheados en Capa Bronce (`data/bronze/`), garantizando la ejecución completa de Silver, Gold, Puerta de Calidad Pandera y Benchmark sin depender de red ni límites de tasa en vivo.
* **¿Fallo en la terminal o bloqueo de proceso?**
  - Si por alguna razón la terminal se congela, tener a mano el comando rápido de pruebas unitarias:
    ```bash
    python -m unittest tests/test_optimizacion_dataset.py
    ```
    Este corre en apenas 0.4 segundos y muestra 10/10 pruebas OK.
* **¿El proyector no reconoce la resolución?**
  - En el navegador presionar `Ctrl + 0` para restaurar zoom 100 % o `F11` para pantalla completa.
