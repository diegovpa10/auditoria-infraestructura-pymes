# Relatoría Final E4 — Tablero Público, Inteligencia de Datos y Cierre del Observatorio

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta:** `e4` | **Fecha:** Diciembre 2026
**Repositorio:** `https://github.com/diegovpa10/auditoria-infraestructura-pymes`

---

## 1. ¿Qué nos propusimos?

Integrar todo el trabajo de **Ingeniería de Datos**, **Análisis Estadístico** y **Calidad en los Sistemas de Información** en un producto público accesible para usuarios finales y tomadores de decisiones: construir el tablero interactivo en **Streamlit** (`tablero/app.py`) listo para despliegue en la nube, generar un reporte ejecutivo no técnico de **exactamente 2 páginas** (`docs/reporte-inteligencia-cliente.pdf`), consolidar el reporte técnico completo (`docs/reporte-final.pdf` y `.md`) sin inconsistencias entre cifras, documentar el guion de portafolio de 2 minutos y cerrar el repositorio bajo la etiqueta oficial `e4` con todas las puertas de calidad aprobadas.

---

## 2. ¿Qué hicimos?

- **Producto Público (`tablero/`):** Se desarrolló `tablero/data_loader.py` y `tablero/app.py` con 5 pestañas: (1) Resumen ejecutivo y certificación **Sello TDL** (`95.04 %` disponibilidad, `100 %` completitud Gold, `76 %` cobertura, `0` cuarentena); (2) Pronóstico **Holt-Winters** a 6 meses con traducción gerencial; (3) Resultados del experimento factorial $2^3$, ANOVA $3 \times 3$ y optimización medida (`3.96x`, `-76.73 %` disco); (4) Mapa interactivo geoespacial DENUE de Colima junto al mapa multivariado PCA (`75.06 %` varianza) y MANOVA; (5) Descarga abierta de CSVs certificados `CC-BY-4.0`.
- **Reportes y Comunicación:** Se creó `src/publish/generar_reporte_cliente_pdf.py`, generando `docs/reporte-inteligencia-cliente.pdf` en **exactamente 2 páginas** con 3 hallazgos principales, evidencia y plan de acción de 4 medidas. Asimismo se actualizaron `src/publish/generar_reporte_pdf.py` y `docs/reporte-final.md` incorporando los hallazgos de series de tiempo, diseño experimental, PCA/MANOVA, IEEE 730, ISO 25010/25012 y PSP, y se redactó `docs/E4/guion-video.md`.
- **Estandarización Documental y Verificación:** Se alinearon las cuatro relatorías (`E1`–`E4`), los cuatro `ENTREGA.md` desglosados por las tres materias, `README.md`, las pruebas unitarias (`tests/test_tablero.py`, alcanzando `39` pruebas en `unittest`), linter `ruff`, cobertura `coverage >= 60 %` (`76 %`), `pip-audit` y `gitleaks`.

---

## 3. ¿Qué decidimos y por qué?

- **Desacoplar la carga de datos (`tablero/data_loader.py`) de la interfaz Streamlit:** Permite probar la integridad de todas las tablas Gold, JSON estadísticos y metadatos con `unittest` estándar sin depender de levantar un servidor gráfico en CI.
- **Leer cifras dinámicamente desde `data/gold/` en reportes y tablero:** Garantiza coherencia absoluta entre lo que calcula el laboratorio, lo que publica `data/public/` y lo que lee el cliente en PDF o Streamlit.
- **Validar programáticamente el límite estricto de 2 páginas:** `compilar_reporte_cliente_pdf()` verifica `doc.page == 2` y falla si alguna edición provoca desbordamiento hacia una tercera página.

---

## 4. ¿Qué salió mal y cómo lo corregimos?

- **Nombres de columnas e imágenes en primera versión del tablero y reporte cliente:** Al probar `tablero/data_loader.py` y `generar_reporte_cliente_pdf.py` se detectó un `KeyError` (`cves_en_kev` vs `conteo_kev_catalogo`, `pronostico` vs `pronostico_cves`) y nombres de gráficas desactualizados respecto a `docs/figuras/`. El fallo fue detectado inmediatamente por `tests/test_tablero.py` y corregido consultando directamente las columnas reales de `data/gold/*.csv`.
- **Entidad LaTeX literal dentro de ReportLab:** Se detectó una expresión `$\times$` que habría aparecido como texto crudo en el PDF técnico y se reemplazó por `&times;`.
- **Desincronización histórica en `README.md` y `ENTREGA.md`:** Cifras previas (`26` pruebas, `3.54x`, `2,019` CVEs) fueron auditadas y actualizadas integralmente a los valores finales medidos (`39` pruebas, `3.96x`, `2,024` CVEs).

---

## 5. ¿Qué aprendimos?

### Ingeniería de Datos
Una arquitectura Medallion bien construida permite construir múltiples productos finales (APIs/datasets en Parquet, reportes PDF automáticos y tableros interactivos) reutilizando exactamente los mismos contratos de datos sin duplicar transformaciones.

### Análisis Estadístico para Ciencia de Datos
El valor último del modelado (`Holt-Winters`, `ANOVA`, `PCA/MANOVA`) no radica solo en sus estadísticos `p` o `RMSE`, sino en traducirlos a decisiones comprensibles para una gerencia no técnica (cuándo parchar, qué software priorizar y en qué municipios enfocar esfuerzos).

### Calidad en los Sistemas de Información
Mantener sincronizada la documentación, las pruebas automáticas y los indicadores de disponibilidad en un proyecto integrado de tres materias y **trabajo individual** solo es viable cuando las puertas de calidad automatizadas verifican cada cambio antes del cierre.

---

## 6. Evidencias

- Tablero público Streamlit: [app.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/tablero/app.py), [data_loader.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/tablero/data_loader.py), [test_tablero.py](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/tests/test_tablero.py)
- Reporte cliente (2 páginas) y Reporte final: [reporte-inteligencia-cliente.pdf](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/reporte-inteligencia-cliente.pdf), [reporte-final.pdf](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/reporte-final.pdf), [reporte-final.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/reporte-final.md)
- Entrega E4 y guion de video: [ENTREGA.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/E4/ENTREGA.md), [guion-video.md](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/E4/guion-video.md)
- Documentación de calidad y laboratorio: [docs/calidad/](file:///C:/Dev2/observatorio-pymes/observatorio-pymes/docs/calidad/cierre-auditoria-madurez-tdl.md) y `laboratorio/`

---

## Uso de IA generativa

Se utilizó Antigravity como asistente técnico para estructurar la aplicación en Streamlit, diseñar la maquetación exacta de dos páginas en ReportLab y refactorizar las pruebas unitarias e integración documental E4. Cada cifra, prueba estadística, gráfica, compilación PDF y corrida de CI fue ejecutada y verificada directamente en el entorno del proyecto por el autor individual Diego Vargas Pérez Arce.
