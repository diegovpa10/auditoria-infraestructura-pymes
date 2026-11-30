# Ficha Técnica de Entrega E4 · Demo Day, Pitch y Reporte Final

**Proyecto:** Observatorio de exposición digital de pymes de distribución (Colima)  
**Autor:** Diego Vargas  
**Institución:** Instituto Tecnológico de Colima · TecNM  
**Fecha:** 2026-11-29  
**Etiqueta objetivo:** `e4`  
**Ponderación:** 15 % de la Unidad 4 (Evaluación y Cierre Final)  

---

## 1. Inventario de Entregables E4

| Requisito E4 | Implementación en el Repositorio | Descripción y Enlace |
| :--- | :--- | :--- |
| **1. Presentación y Pitch (7 min)** | [`docs/E4/PITCH.md`](PITCH.md)<br>[`docs/E4/diapositivas.html`](diapositivas.html) | Guion oficial minuto a minuto (0:00 a 7:00) con libreto palabra por palabra, cronograma de diapositivas y diapositivas interactivas en HTML5/CSS autónomas listas para proyectar en pantalla completa (F11). |
| **2. Demostración en Vivo (Live Demo)** | [`docs/E4/demo-en-vivo.md`](demo-en-vivo.md) | Guía operativa paso a paso para los 75 segundos de demo en vivo: ejecución en consola del pipeline y benchmark en ~13s, visualizador cartográfico interactivo Leaflet y exploración de datos Parquet. |
| **3. Matriz de Preguntas Cruzadas (5 min)** | [`docs/E4/preguntas-frecuentes-jurado.md`](preguntas-frecuentes-jurado.md) | Banco de las 10 preguntas técnicas y metodológicas más difíciles del jurado docente (arquitectura Medallion, Pandera, sesgos, UTM 13N, Parquet, vectorización y modelo de negocio) con respuestas fundamentadas. |
| **4. Reporte Técnico Ejecutivo (PDF)** | [`docs/reporte-final.pdf`](../reporte-final.pdf)<br>[`src/publish/generar_reporte_pdf.py`](../../src/publish/generar_reporte_pdf.py) | Documento formal de 6 páginas compilado en ReportLab con portada institucional, manual de reproducción para terceros, tablas de benchmarking, ética, modelo de sostenibilidad y numeración dinámica de páginas. |
| **5. Reporte Técnico Maestro (Markdown)** | [`docs/reporte-final.md`](../reporte-final.md) | Memoria técnica integral de 9 secciones detallando la arquitectura de datos, código fuente, gobernanza ética, optimizaciones y análisis de resultados. |
| **6. Modelo de Negocio y Sostenibilidad** | Sección 7 de [`docs/reporte-final.pdf`](../reporte-final.pdf) y [`docs/reporte-final.md`](../reporte-final.md) | Propuesta de valor y modelo de monetización B2B (CANACINTRA, COPARMEX, ISPs), B2B actuarial (aseguradoras de ciber-riesgo) y fondos de ciencia aplicada para infraestructura crítica. |
| **7. Relatoría Final de Aprendizaje** | Sección 8 de [`docs/reporte-final.pdf`](../reporte-final.pdf) y [`docs/reporte-final.md`](../reporte-final.md) | Síntesis reflexiva sobre competencias profesionales adquiridas en ingeniería de datos, calidad de software, profiling y gobernanza ética de extremo a extremo. |
| **8. Registro de Calidad PSP** | [`calidad/tiempo-diego.csv`](../../calidad/tiempo-diego.csv)<br>[`calidad/defectos-diego.csv`](../../calidad/defectos-diego.csv) | Bitácoras PSP de tiempo y defectos consolidadas para las cinco etapas del proyecto integrador (E0, E1, E2, E3 y E4). |
| **9. Suite de Pruebas Automatizadas** | [`tests/`](../../tests/) | 26 pruebas unitarias pasando al 100 % (`python -m unittest discover -s tests`), garantizando reproducibilidad sin tocar la red. |

---

## 2. Síntesis Consolidada del Proyecto Integrador (E0 $\rightarrow$ E4)

El desarrollo del Observatorio de Ciberseguridad e Infraestructura PYME a lo largo del semestre transitó por cinco hitos fundamentales:

* **Etapa E0 (Concepción y Alcance):** Levantamiento de inventario de infraestructura representativa de una pyme distribuidora de agroquímicos en Colima (módems, cámaras IP, Windows/Office, impresoras, CONTPAQi y soporte remoto) y diseño de extractores Bronze.
* **Etapa E1 (Capa Silver, Imputación y Pandera):** Integración de NVD + CISA KEV, diagnóstico formal de faltantes (mecanismo MAR en CVSS), imputación justificada por medianas condicionadas y primera puerta de calidad con Pandera y cuarentena de anomalías.
* **Etapa E2 (Fuente Geoespacial, Linaje y Ética):** Integración de DENUE (INEGI), proyección métrica a UTM Zona 13N con GeoPandas, generación de mapas formal (PNG 300 DPI) e interactivo (Leaflet HTML), política de Cero Datos Personales (`PYME-DIST-COL-XXX`), análisis de `robots.txt` y 100 % de linaje criptográfico trazable.
* **Etapa E3 (Capa Oro, Optimización y Publicación):** Aceleración de 3.54x con vectorización `np.select`, reducción de memoria RAM en -41.42 % (pico de 12.47 MB con `tracemalloc`), almacenamiento columnar en Apache Parquet (-76.84 % en disco, 2.56x más rápido en I/O), publicación abierta en `data/public/` bajo licencia CC BY 4.0 y Datasheet for Datasets estandarizado (Gebru et al., ACM 2021).
* **Etapa E4 (Demo Day, Pitch y Cierre):** Pitch de 7 minutos con guion palabra por palabra, guía de demostración en vivo, matriz de preguntas del jurado, reporte técnico ejecutivo en PDF (`docs/reporte-final.pdf`) y modelo de sostenibilidad económica.

---

## 3. Instrucciones de Ejecución para el Demo Day en Vivo

1. **Abrir la presentación interactiva:** Abrir en el navegador [`docs/E4/diapositivas.html`](diapositivas.html) y presionar `F11` para modo pantalla completa. Navegar con teclas de flecha `←` y `→`.
2. **Ejecutar el pipeline en vivo:** En la terminal de VS Code ejecutar:
   ```bash
   python src/benchmark/benchmark_optimizacion.py
   ```
   *Tiempo de ejecución: ~13 segundos con 0 errores y reporte de métricas en tiempo real.*
3. **Proyectar el mapa interactivo:** En el navegador abrir [`docs/E2/mapa_distribucion.html`](../E2/mapa_distribucion.html) y hacer zoom sobre Tecomán y Colima mostrando los marcadores anonimizados.
4. **Verificar el reporte PDF:** Abrir [`docs/reporte-final.pdf`](../reporte-final.pdf) para entrega o inspección del jurado docente.

---

## 4. Lista de Cotejo Pre-Tag `e4`

- [x] Guion oficial de Pitch de 7 minutos estructurado minuto a minuto en `docs/E4/PITCH.md`.
- [x] Diapositivas interactivas en HTML5 autónomo listas para proyectar en `docs/E4/diapositivas.html`.
- [x] Guía de demostración en vivo (Live Demo) paso a paso en `docs/E4/demo-en-vivo.md`.
- [x] Matriz de preparación para los 5 minutos de preguntas cruzadas en `docs/E4/preguntas-frecuentes-jurado.md`.
- [x] Reporte técnico ejecutivo compilado en PDF en `docs/reporte-final.pdf` (6 páginas formales con ReportLab).
- [x] Memoria técnica maestra en Markdown en `docs/reporte-final.md`.
- [x] Modelo de negocio y sostenibilidad financiera desarrollado en el reporte.
- [x] Relatoría final de aprendizaje y competencias de ingeniería documentada.
- [x] Suite de 26 pruebas unitarias pasando al 100 % (`python -m unittest discover -s tests`).
- [x] Registros de calidad PSP de tiempo y defectos actualizados para E4 en `calidad/`.
- [x] Workflow `.github/workflows/extraer.yml` actualizado.
- [x] Generar etiqueta git `e4` (`git tag -a e4 -m "..." && git push origin e4`) antes del viernes 4 de diciembre a las 23:59 hrs.
