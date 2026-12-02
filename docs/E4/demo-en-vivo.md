# Guía de Demostración en Vivo (Live Demo) · Demo Day
## Secuencia Paso a Paso con Tablero Streamlit + Plan B Local

* **Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
* **Duración dentro del Pitch:** `2:30` minutos recomendados (`minuto 2:00 a 4:30`).

---

### Preparación Previa (15 Minutos Antes del Pitch)

1. **Despertar el Tablero Público en Streamlit Community Cloud:**
   - Abre **[https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/](https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/)** en **Chrome o Edge** `10–15` minutos antes de exponer para sacarla del estado de suspensión (*sleep*).
   - Deja abiertas en el navegador estas 4 pestañas listas:
     1. **Tablero Público en Streamlit** (`https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/` o respaldo local `http://localhost:8501`).
     2. **Diapositivas de Apoyo:** `docs/E4/diapositivas.html`.
     3. **Reporte Cliente (2 páginas):** `docs/reporte-inteligencia-cliente.pdf`.
     4. **Repositorio y GitHub Actions:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes/actions`.
2. **Respaldo Local en Terminal (Plan B sin internet):**
   En `C:\Dev2\observatorio-pymes\observatorio-pymes`:
   ```powershell
   streamlit run tablero/app.py
   ```
   Y en una segunda terminal de PowerShell ten a mano el comando de verificación rápida por si el jurado pide ver ejecución en consola:
   ```powershell
   python -m ruff check src tests laboratorio tablero ; python -m coverage run -m unittest discover -s tests ; python -m coverage report --fail-under=60
   ```

---

### Secuencia en Vivo Frente al Jurado

#### 1. Pestaña 1: Lote Entrante en Vivo → Puerta Pandera → Actualización + Sello TDL (`40 seg`)
- Abre el panel **"Demo en Vivo E4: Simular Lote Nuevo → Puerta Pandera → Actualizar Tablero"** y haz clic en **"Ingestar lote nuevo y validar con Pandera"**.
- Muestra al jurado cómo de `4` registros entrantes (`2026-12`), **`3` válidos aprueban el contrato `esquema_gold` y actualizan en tiempo real el KPI de CVEs y la gráfica histórica**, mientras **`1` corrupto (`total_cves = -5`, `cvss_promedio = 14.5`) es interceptado hacia cuarentena** mostrando su `motivo_cuarentena` exacto.
- Señala las 3 **Puertas de Calidad Activas** en la barra lateral (`Pandera: 0 cuarentena`, `CI: Ruff + 40 tests + Gitleaks`, `Supuestos: Ljung-Box p=0.927 / Pillai`) y la matriz **Sello TDL**. *(Si piden corrida real de consola, ejecuta `python src/silver/limpieza.py` y `python src/gold/series.py`).*

#### 2. Pestaña 2: Pronóstico de Series de Tiempo (`30 seg`)
- Muestra el recuadro verde en lenguaje gerencial (**`Holt-Winters`**, `RMSE = 98.245`, repunte de **`283` a `427` CVEs/mes**).
- Señala la tabla comparativa contra `Holt`, `ARIMA(0,1,2)` y `SES`, junto al resultado **Puerta 3 (`Ljung-Box p(12) = 0.9274 > 0.05`)**.

#### 3. Pestaña 3: Experimento Factorial $2^3$ y Optimización Medida (`30 seg`)
- Explica que la adopción de **Parquet Snappy** no fue intuitiva sino demostrada en experimento aleatorizado (`F = 115.33, p = 3.84e-8`; confirmación `228.10 ± 4.99 ms`).
- Señala la tabla de **Antes vs. Después**: **`3.96x`** velocidad Gold (`11.38 → 2.87 ms`), **`-76.73 %`** disco Silver y **`-41.28 %`** RAM Gold.

#### 4. Pestaña 4 y 5: Mapa DENUE Colima, PCA/MANOVA y Datos Abiertos (`30 seg`)
- Interactúa brevemente con el mapa Leaflet (`Tecomán 40`, `Colima 27`, `Manzanillo 13`) y señala el gráfico **PCA (`PC1 + PC2 = 75.06 %`)** + **MANOVA (`Traza de Pillai p = 5.86e-19`)**.
- Termina en Pestaña 5 mostrando los botones de descarga directa y hashes SHA-256 bajo licencia **`CC-BY-4.0`**, antes de mostrar las 2 páginas de `docs/reporte-inteligencia-cliente.pdf`.

---

### Plan B Instantáneo (Contingencia Técnica en Vivo)
- **Si Streamlit Cloud entra en suspensión o falla el Wi-Fi del aula:** Cambia de pestaña a `http://localhost:8501` corriendo localmente con `streamlit run tablero/app.py` (tarda `0` segundos en cargar desde `data/gold/` y `data/public/` locales).
- **Si un evaluador solicita evidencia de CI / APIs caídas:** Abre `docs/E3/plan-b-resiliencia.md` y muestra cómo el pipeline opera en modo autónomo con caché inmutable Bronze y hashes deterministas LF.
