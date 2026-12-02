# Entrega Final E4 — Observatorio Público, Reporte Cliente, Demo Day y Cierre

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Etiqueta / Tag oficial:** `e4`
**Relatoría Final E4:** [docs/relatoria-final-E4.md](../relatoria-final-E4.md)

---

## 1. Ingeniería de Datos (Producto Público, Despliegue y Reproducibilidad)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Tablero público interactivo Streamlit | `tablero/app.py`, `tablero/data_loader.py`, [App en línea](https://auditoria-infraestructura-pymes-l9vgcq82bfcylu7bhxl6sc.streamlit.app/) | 5 pestañas + demo en vivo Puerta Pandera, mapa DENUE, PCA/MANOVA y descarga `CC-BY-4.0` |
| Repositorio y datos abiertos listos para terceros | `data/public/`, `README.md`, `requirements.txt` | Listo para clonado limpio y despliegue directo en **Streamlit Community Cloud** (`tablero/app.py`) |
| Documentación completa de arquitectura | `docs/reporte-final.md`, `docs/reporte-final.pdf`, `src/publish/generar_reporte_pdf.py` | Integra Bronze/Silver/Gold/Public, optimización medida (`3.96x`, `-76.73 %`) y Plan B |

---

## 2. Análisis Estadístico para Ciencia de Datos (Comunicación a Cliente y Evidencia Integral)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Reporte de inteligencia para cliente (**2 páginas**) | `docs/reporte-inteligencia-cliente.pdf`, `src/publish/generar_reporte_cliente_pdf.py` | Compilado en **exactamente 2 páginas** en lenguaje gerencial con 3 hallazgos principales y 4 acciones |
| Integración estadística en reporte final y tablero | `docs/reporte-final.pdf`, `tablero/app.py` (pestañas 2, 3 y 4) | Pronóstico `Holt-Winters` (`283 → 427` CVEs/mes), factorial $2^3$/ANOVA $3\times 3$, PCA (`75.06 %`) y MANOVA Pillai |

---

## 3. Calidad en los Sistemas de Información (Sello TDL, Pitch, Guion y Verificación CI)

| Evidencia / Entregable | Ubicación en Repositorio | Estado / Resultado Verificado |
| :--- | :--- | :--- |
| Certificación integral **Sello TDL** | `docs/calidad/`, `tablero/app.py` | `95.04 %` disponibilidad CI, `100 %` completitud Oro, `76 %` cobertura (**40** pruebas), `0` secretos, `0` críticos |
| Material de presentación Demo Day y portafolio | `docs/E4/PITCH.md`, `docs/E4/diapositivas.html`, `docs/E4/guion-video.md` | Guion de portafolio de 2 minutos, pitch de 5 min, guion de demo en vivo y FAQ técnico-jurado |
| Relatoría Final E4 con 6 preguntas + uso de IA | `docs/relatoria-final-E4.md` | Estandarizada junto con relatorías `E1`–`E3` y matrices `ENTREGA.md` |

---

## 4. Issues Atendidos en E4 y Estado de Pruebas Final

- **E4-01 (Cerrado):** Sincronización de nombres reales de columnas (`conteo_kev_catalogo`, `pronostico_cves`, `grupo`) entre `data/gold/` y `tablero/app.py` + `generar_reporte_cliente_pdf.py`, verificada por `tests/test_tablero.py`.
- **E4-02 (Cerrado):** Eliminación de cifras históricas obsoletas (`26 pruebas`, `3.54x`, `2,019 CVEs`) para reflejar el corte final verificado (**`40` pruebas unitarias aprobadas en `unittest`**, cobertura **`76 %`**, **`0` errores Ruff**, **`0` secretos Gitleaks**).
