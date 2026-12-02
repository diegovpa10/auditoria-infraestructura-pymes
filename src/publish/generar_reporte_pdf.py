"""Compilador de Reporte Técnico Ejecutivo Final a formato PDF (docs/reporte-final.pdf).
Utiliza ReportLab para generar un documento formal de alta calidad con portada,
encabezados, pies de página numerados, tablas ejecutivas y tipografía estructurada.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

RAIZ_PROYECTO = Path(__file__).resolve().parents[2]


class NumberedCanvas(canvas.Canvas):
    """Canvas de dos pasadas para calcular e imprimir dinámicamente el total de páginas."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages: int):
        # Omitir encabezados y numeración en la portada (página 1)
        if self._pageNumber == 1:
            return

        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))

        # Encabezado superior
        self.drawString(
            54,
            750,
            "Observatorio de Ciberseguridad e Infraestructura PYME · Reporte Técnico Final",
        )
        self.drawRightString(612 - 54, 750, "TecNM Colima · Entrega E4")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(54, 742, 612 - 54, 742)

        # Pie de página inferior
        self.line(54, 48, 612 - 54, 48)
        self.drawString(
            54,
            36,
            "Autor: Diego Vargas · Licencia Creative Commons Attribution 4.0 International (CC BY 4.0)",
        )
        page_str = f"Página {self._pageNumber} de {total_pages}"
        self.drawRightString(612 - 54, 36, page_str)
        self.restoreState()


def compilar_reporte_pdf(ruta_salida: Path | None = None) -> Path:
    """Compila el reporte ejecutivo final en PDF."""
    pdf_path = ruta_salida or (RAIZ_PROYECTO / "docs" / "reporte-final.pdf")
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    # Estilos tipográficos
    styles = getSampleStyleSheet()

    c_navy = colors.HexColor("#0A2540")       # Navy ejecutiva
    c_accent = colors.HexColor("#0284C7")     # Sky Blue
    c_text = colors.HexColor("#334155")       # Slate 700
    c_muted = colors.HexColor("#64748B")      # Slate 500
    c_card_bg = colors.HexColor("#F8FAFC")    # Slate 50
    c_border = colors.HexColor("#CBD5E1")     # Slate 300

    title_cover = ParagraphStyle(
        "CoverTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=26,
        leading=32,
        textColor=c_navy,
        spaceAfter=12,
    )

    subtitle_cover = ParagraphStyle(
        "CoverSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=13,
        leading=18,
        textColor=c_muted,
        spaceAfter=24,
    )

    h1_style = ParagraphStyle(
        "SectionH1",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=c_navy,
        spaceBefore=18,
        spaceAfter=10,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        "SectionH2",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=c_accent,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True,
    )

    body_style = ParagraphStyle(
        "BodyTextCustom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=14,
        textColor=c_text,
        spaceAfter=8,
    )

    bullet_style = ParagraphStyle(
        "BulletCustom",
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4,
    )

    code_style = ParagraphStyle(
        "CodeBox",
        parent=styles["Normal"],
        fontName="Courier",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#F1F5F9"),
        borderPadding=6,
        spaceBefore=4,
        spaceAfter=8,
    )

    story = []

    # ==========================================
    # PORTADA FORMAL (PÁGINA 1)
    # ==========================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("TECNOLÓGICO NACIONAL DE MÉXICO · INSTITUTO TECNOLÓGICO DE COLIMA", ParagraphStyle(
        "InstHeader", fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=c_accent, spaceAfter=8
    )))
    story.append(Paragraph("DEPARTAMENTO DE SISTEMAS Y COMPUTACIÓN · PROYECTO INTEGRADOR", ParagraphStyle(
        "InstSub", fontName="Helvetica", fontSize=9, leading=12, textColor=c_muted, spaceAfter=20
    )))
    story.append(HRFlowable(width="100%", thickness=2.5, color=c_accent, spaceBefore=0, spaceAfter=25))

    story.append(Paragraph("Observatorio de Ciberseguridad e Infraestructura PYME de Colima", title_cover))
    story.append(Paragraph(
        "Reporte Técnico Ejecutivo, Diagnóstico de Exposición Digital, "
        "Arquitectura de Datos Medallion y Modelo de Sostenibilidad",
        subtitle_cover,
    ))

    # Tarjeta de Datos de Identificación en Portada
    datos_portada = [
        [Paragraph("<b>Autor:</b>", body_style), Paragraph("Diego Vargas Pérez Arce (Trabajo Individual)", body_style)],
        [Paragraph("<b>Programa:</b>", body_style), Paragraph("Ingeniería en Sistemas Computacionales · TecNM Colima", body_style)],
        [Paragraph("<b>Etiqueta Oficial:</b>", body_style), Paragraph("<b>Tag 'e4' (Demo Day, Sello TDL y Cierre)</b>", body_style)],
        [Paragraph("<b>Materias Integradas:</b>", body_style), Paragraph("Ingeniería de Datos · Análisis Estadístico · Calidad en los SI", body_style)],
        [Paragraph("<b>Fecha de Entrega:</b>", body_style), Paragraph("Diciembre 2026", body_style)],
        [Paragraph("<b>Repositorio:</b>", body_style), Paragraph("https://github.com/diegovpa10/auditoria-infraestructura-pymes", body_style)],
        [Paragraph("<b>Licencia:</b>", body_style), Paragraph("Creative Commons Attribution 4.0 International (CC BY 4.0)", body_style)],
    ]
    t_portada = Table(datos_portada, colWidths=[130, 370])
    t_portada.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), c_card_bg),
        ("BOX", (0, 0), (-1, -1), 1, c_border),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
        ("PADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t_portada)

    story.append(Spacer(1, 30))
    story.append(Paragraph(
        "<b>Síntesis de Impacto:</b> Integración de 2,024 CVEs (NIST NVD / CISA KEV) y 119 PYMES químicas (INEGI DENUE) "
        "con calidad automática Pandera, 100 % de linaje trazable, aceleración de 3.96x, ahorro de 76.7 % en Apache Parquet, "
        "pronóstico Holt-Winters validado (Ljung-Box p=0.927), ANOVA factorial, PCA/MANOVA y Sello TDL (95.04 % disponibilidad CI).",
        ParagraphStyle("CoverSummary", parent=body_style, fontName="Helvetica-Oblique", textColor=c_muted, spaceAfter=0)
    ))

    story.append(PageBreak())

    # ==========================================
    # SECCIÓN 1: RESUMEN EJECUTIVO
    # ==========================================
    story.append(Paragraph("1. Resumen Ejecutivo y Motivación del Observatorio", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "En el estado de Colima, las pequeñas y medianas empresas dedicadas al comercio y distribución mayorista "
        "de productos químicos, fertilizantes y plaguicidas representan una pieza neurálgica para la economía agrícola. "
        "No obstante, el <b>79.8 % de estas empresas son microempresas</b> de menos de cinco trabajadores. Estas organizaciones "
        "carecen de presupuestos para departamentos de tecnologías de la información (TI) y no cuentan con personal de ciberseguridad.",
        body_style,
    ))
    story.append(Paragraph(
        "Esta realidad provoca un fenómeno crítico: la <b>falsa sensación de seguridad</b>. Las pymes asumen que no sufren incidentes "
        "porque no registran alertas; sin embargo, la evidencia demuestra que no reportan incidentes debido a que carecen de telemetría "
        "para detectarlos. Para cerrar esta brecha, el presente proyecto construyó un observatorio de ingeniería de datos continuo "
        "que monitorea la superficie de exposición del parque tecnológico común sin invadir redes privadas.",
        body_style,
    ))

    # Cuadro de Métricas Clave
    metricas_cards = [
        [
            Paragraph("<b>2,024</b><br/><font size=7 color='#64748B'>VULNERABILIDADES ÚNICAS</font>", ParagraphStyle("M1", parent=body_style, alignment=1)),
            Paragraph("<b>119</b><br/><font size=7 color='#64748B'>PYMES GEOESPACIALES</font>", ParagraphStyle("M2", parent=body_style, alignment=1)),
            Paragraph("<b>95.04 %</b><br/><font size=7 color='#64748B'>DISPONIBILIDAD CI (TDL)</font>", ParagraphStyle("M3", parent=body_style, alignment=1)),
            Paragraph("<b>100 %</b><br/><font size=7 color='#64748B'>COMPLETITUD ISO 25012</font>", ParagraphStyle("M4", parent=body_style, alignment=1)),
            Paragraph("<b>-76.7 %</b><br/><font size=7 color='#64748B'>AHORRO EN DISCO (PARQUET)</font>", ParagraphStyle("M5", parent=body_style, alignment=1)),
        ]
    ]
    t_cards = Table(metricas_cards, colWidths=[100, 100, 100, 100, 100])
    t_cards.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#93C5FD")),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#BFDBFE")),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(t_cards)
    story.append(Spacer(1, 12))

    # ==========================================
    # SECCIÓN 2: ARQUITECTURA MEDALLION
    # ==========================================
    story.append(Paragraph("2. Arquitectura de Datos Medallion y Gobernanza", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "El observatorio implementa el patrón de arquitectura Medallion desacoplado en cuatro capas estandarizadas:",
        body_style,
    ))

    tabla_arquitectura = [
        [Paragraph("<b>Capa</b>", body_style), Paragraph("<b>Ubicación</b>", body_style), Paragraph("<b>Tecnologías y Métodos</b>", body_style), Paragraph("<b>Propósito y Garantías</b>", body_style)],
        [
            Paragraph("<b>Bronze</b> (Raw)", body_style),
            Paragraph("<code>data/bronze/</code>", code_style),
            Paragraph("REST v2.0, Requests, Gzip, JSON, SHA-256", body_style),
            Paragraph("Ingesta cruda inmutable de NIST NVD, CISA KEV y DENUE INEGI con metadatos de procedencia.", body_style),
        ],
        [
            Paragraph("<b>Silver</b> (Refined)", body_style),
            Paragraph("<code>data/silver/</code>", code_style),
            Paragraph("Pandera, GeoPandas, UTM 13N, Imputación MAR", body_style),
            Paragraph("Deduplicación, puerta de calidad declarativa, desvío a cuarentena y Cero Datos Personales.", body_style),
        ],
        [
            Paragraph("<b>Gold</b> (Analytics)", body_style),
            Paragraph("<code>data/gold/</code>", code_style),
            Paragraph("Winsorización IQR/MAD, MinMax, Z-Score, Apache Parquet", body_style),
            Paragraph("Series mensuales contiguas (2021-2026), agregación municipal y matriz maestra de linaje.", body_style),
        ],
        [
            Paragraph("<b>Public</b> (Open Data)", body_style),
            Paragraph("<code>data/public/</code>", code_style),
            Paragraph("Dual CSV/Parquet, CC BY 4.0, Datasheet ACM", body_style),
            Paragraph("Datasets curados listos para terceros con catálogo de firmas <code>metadata.json</code>.", body_style),
        ],
    ]
    t_arq = Table(tabla_arquitectura, colWidths=[70, 95, 150, 185])
    t_arq.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
        ("BOX", (0, 0), (-1, -1), 1, c_border),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, c_border),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t_arq)
    story.append(Spacer(1, 12))

    # ==========================================
    # SECCIÓN 3: MANUAL DE REPRODUCCIÓN
    # ==========================================
    story.append(Paragraph("3. Manual Operativo de Reproducción para Terceros", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "Cualquier tercero puede clonar y ejecutar el observatorio en su estación de trabajo de forma completamente "
        "reproducible siguiendo estos pasos:",
        body_style,
    ))

    story.append(Paragraph("<b>Paso 1: Instalación y Verificación de Suite de Pruebas Unitarias</b>", h2_style))
    story.append(Paragraph(
        "Clonar el repositorio, instalar dependencias y ejecutar las 40 pruebas unitarias, linter Ruff y cobertura (&ge; 60 %):",
        body_style,
    ))
    story.append(Paragraph(
        "git clone https://github.com/diegovpa10/auditoria-infraestructura-pymes.git<br/>"
        "cd auditoria-infraestructura-pymes<br/>"
        "pip install -r requirements.txt<br/>"
        "python -m ruff check src tests laboratorio tablero<br/>"
        "python -m coverage run -m unittest discover -s tests &amp;&amp; python -m coverage report --fail-under=60",
        code_style,
    ))

    story.append(Paragraph("<b>Paso 2: Ejecución del Pipeline Completo, Laboratorio Estadístico y Tablero</b>", h2_style))
    story.append(Paragraph(
        "Ejecutar los módulos de ingesta, refinamiento, laboratorio estadístico y tablero público en Streamlit:",
        body_style,
    ))
    story.append(Paragraph(
        "# Capa Bronze -&gt; Silver -&gt; Gold -&gt; Optimización y Publicación CC-BY-4.0<br/>"
        "python src/bronze/kev.py &amp;&amp; python src/bronze/nvd.py &amp;&amp; python src/bronze/denue.py<br/>"
        "python src/silver/limpieza.py &amp;&amp; python src/silver/geo.py<br/>"
        "python src/gold/series.py &amp;&amp; python src/gold/geo.py<br/>"
        "python src/benchmark/benchmark_optimizacion.py &amp;&amp; python src/publish/publicar_dataset.py<br/><br/>"
        "# Laboratorio Estadístico (Series, ANOVA 2^3 / 3x3, PCA/MANOVA) y Tablero Público<br/>"
        "python -m laboratorio.mod_01_series_tiempo &amp;&amp; python -m laboratorio.mod_02_experimento_factorial &amp;&amp; python -m laboratorio.mod_03_multivariado<br/>"
        "streamlit run tablero/app.py",
        code_style,
    ))

    story.append(PageBreak())

    # ==========================================
    # SECCIÓN 4: ÉTICA, LEGALIDAD Y PRIVACIDAD
    # ==========================================
    story.append(Paragraph("4. Cumplimiento Ético, Legal y Cero Datos Personales", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "El proyecto se rige por la <b>Declaración de Ética y Legalidad</b> formalizada en <code>docs/etica-datos.md</code>:",
        body_style,
    ))
    story.append(Paragraph(
        "• <b>Política de Cero Datos Personales:</b> En apego a la LFPDPPP, en la Capa Silver se eliminaron todos los nombres comerciales, "
        "razones sociales, teléfonos y correos, sustituyéndolos por seudónimos deterministas estables (<code>PYME-DIST-COL-001</code> a <code>119</code>).",
        bullet_style,
    ))
    story.append(Paragraph(
        "• <b>Auditoría Empírica de Robots.txt:</b> Inspección formal en los dominios de NIST, CISA e INEGI, garantizando que el 100 % del tráfico "
        "se realice a través de endpoints REST públicos y paquetes de datos abiertos expresamente autorizados.",
        bullet_style,
    ))
    story.append(Paragraph(
        "• <b>Puertas de Calidad con Cuarentena:</b> Implementación de <code>validar_con_cuarentena()</code> con Pandera. Ningún registro defectuoso "
        "es borrado en silencio; se segrega a <code>data/cuarentena/</code> con bitácora forense de regla y columna.",
        bullet_style,
    ))
    story.append(Paragraph(
        "• <b>Mitigación de 5 Sesgos:</b> Tratamiento sistemático del sesgo de reporte (diferenciando NVD teórico de KEV activo), "
        "sesgo de atrición (imputación justificada MAR), sesgo geográfico (ponderación en 10 municipios) y sesgo temporal.",
        bullet_style,
    ))

    story.append(Spacer(1, 10))

    # ==========================================
    # SECCIÓN 5: OPTIMIZACIÓN FORMAL (E3)
    # ==========================================
    story.append(Paragraph("5. Benchmark Cuantitativo de Optimización (Antes vs. Después)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "La etapa E3 implementó mejoras medibles en tiempo de ejecución, memoria RAM y almacenamiento columnar, "
        "registradas en <code>data/gold/metricas_optimizacion.csv</code>:",
        body_style,
    ))

    tabla_benchmark = [
        [Paragraph("<b>Dimensión</b>", body_style), Paragraph("<b>Métrica Específica</b>", body_style), Paragraph("<b>Antes (Línea Base)</b>", body_style), Paragraph("<b>Después (Optimizado)</b>", body_style), Paragraph("<b>Impacto / Factor</b>", body_style)],
        [
            Paragraph("Tiempo CPU", body_style),
            Paragraph("Discretización Riesgo Gold", body_style),
            Paragraph("11.38 ms", body_style),
            Paragraph("2.87 ms", body_style),
            Paragraph("<b>-74.77 % tiempo (3.96x)</b>", body_style),
        ],
        [
            Paragraph("Memoria RAM", body_style),
            Paragraph("Huella Capa Oro (Series)", body_style),
            Paragraph("139.89 KB", body_style),
            Paragraph("82.14 KB", body_style),
            Paragraph("<b>-41.28 % memoria (1.7x)</b>", body_style),
        ],
        [
            Paragraph("Memoria RAM", body_style),
            Paragraph("Huella Capa Silver", body_style),
            Paragraph("1,480.62 KB", body_style),
            Paragraph("1,233.74 KB", body_style),
            Paragraph("<b>-16.67 % memoria (1.2x)</b>", body_style),
        ],
        [
            Paragraph("Memoria RAM", body_style),
            Paragraph("Pico Total del Pipeline", body_style),
            Paragraph("Sin control", body_style),
            Paragraph("15.67 MB", body_style),
            Paragraph("<b>Control con tracemalloc</b>", body_style),
        ],
        [
            Paragraph("Almacenamiento", body_style),
            Paragraph("Silver Vulnerabilidades", body_style),
            Paragraph("1,208.8 KB (CSV)", body_style),
            Paragraph("281.3 KB (Parquet)", body_style),
            Paragraph("<b>-76.73 % disco (4.3x)</b>", body_style),
        ],
        [
            Paragraph("Almacenamiento", body_style),
            Paragraph("Gold Series Mensuales", body_style),
            Paragraph("99.3 KB (CSV)", body_style),
            Paragraph("40.0 KB (Parquet)", body_style),
            Paragraph("<b>-59.74 % disco (2.48x)</b>", body_style),
        ],
        [
            Paragraph("Rendimiento I/O", body_style),
            Paragraph("Lectura Silver Parquet vs CSV", body_style),
            Paragraph("64.16 ms", body_style),
            Paragraph("16.99 ms", body_style),
            Paragraph("<b>3.78x lectura más rápida</b>", body_style),
        ],
        [
            Paragraph("Calidad / Errores", body_style),
            Paragraph("Tasa de Fallos no Controlados", body_style),
            Paragraph("0.0 %", body_style),
            Paragraph("0.0 %", body_style),
            Paragraph("<b>0 errores no atrapados</b>", body_style),
        ],
    ]
    t_bench = Table(tabla_benchmark, colWidths=[80, 140, 95, 95, 90])
    t_bench.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
        ("BOX", (0, 0), (-1, -1), 1, c_border),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, c_border),
        ("PADDING", (0, 0), (-1, -1), 4.5),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t_bench)
    story.append(Spacer(1, 10))

    # ==========================================
    # SECCIÓN 6: DATASET PUBLICADO Y DATASHEET
    # ==========================================
    story.append(Paragraph("6. Publicación Abierta de Datasets y Ficha Técnica (Datasheet)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "En cumplimiento de los principios de Ciencia Abierta, se publicaron tres colecciones curadas en <code>data/public/</code> "
        "bajo la licencia internacional <b>Creative Commons Attribution 4.0 International (CC BY 4.0)</b>:",
        body_style,
    ))
    story.append(Paragraph(
        "1. <code>observatorio_pymes_ciberseguridad_colima</code> (CSV y Parquet): 366 filas &times; 28 columnas con series temporales mensuales (2021-2026).<br/>"
        "2. <code>observatorio_pymes_geoespacial_colima</code> (CSV y Parquet): 119 unidades agroquímicas con coordenadas y distancias métricas.<br/>"
        "3. <code>observatorio_pymes_municipios_riesgo</code> (CSV y Parquet): 10 filas agregadas a nivel municipal.<br/>"
        "4. <code>metadata.json</code>: Catálogo estructurado legible por máquina con hashes SHA-256 para verificación de integridad.",
        code_style,
    ))
    story.append(Paragraph(
        "<b>Datasheet for Datasets (Gebru et al., ACM 2021):</b> La documentación técnica completa en <code>docs/E3/datasheet.md</code> "
        "establece formalmente la motivación, proceso de recolección y preprocesamiento, estipulando de manera vinculante los casos de uso recomendados "
        "(modelado predictivo, planeación de ciberdefensa) frente a los <b>usos estrictamente prohibidos</b> (evaluación crediticia punitiva, "
        "atribución de negligencias o ataques informáticos dirigidos).",
        body_style,
    ))

    story.append(PageBreak())

    # ==========================================
    # SECCIÓN 7: LABORATORIO ESTADÍSTICO (ANÁLISIS ESTADÍSTICO)
    # ==========================================
    story.append(Paragraph("7. Laboratorio Estadístico: Series, Experimentos y Multivariado", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "Las evidencias cuantitativas de <code>laboratorio/</code> (3 notebooks ejecutables reproducibles y "
        "9 gráficas a 300 DPI en <code>docs/figuras/</code>) superan la Puerta de Calidad 3 de supuestos:",
        body_style,
    ))
    tabla_lab = [
        [Paragraph("<b>Módulo</b>", body_style), Paragraph("<b>Metodología y Supuestos (Puerta 3)</b>", body_style), Paragraph("<b>Hallazgo Principal Verificado</b>", body_style)],
        [
            Paragraph("<b>1. Series de Tiempo</b><br/>(61 meses 2021–2026)", body_style),
            Paragraph("Descomposición aditiva vs multiplicativa, ADF, ACF/PACF, CCF y Ljung-Box en residuos.", body_style),
            Paragraph("Ganador: <b>Holt-Winters</b> (RMSE=98.245, MAE=68.478) vs Holt, ARIMA(0,1,2) y SES; Ljung-Box p(12)=0.9274 (ruido blanco); pronóstico 283 a 427 CVEs/mes.", body_style),
        ],
        [
            Paragraph("<b>2. Diseño Experimental</b><br/>(24 corridas 2<sup>3</sup> + 18 en 3&times;3)", body_style),
            Paragraph("Factorial 2<sup>3</sup> aleatorizado (3 bloques), ANOVA 3&times;3 con interacción, fraccionado 2<sup>4-1</sup>, Levene p=0.578, DW=1.605.", body_style),
            Paragraph("<b>Parquet Snappy</b> es el factor dominante (F=115.33, p=3.84e-8 en 2<sup>3</sup>; interacción F=127.42 en 3&times;3). Confirmación óptima: 228.1 &plusmn; 4.99 ms.", body_style),
        ],
        [
            Paragraph("<b>3. Multivariado</b><br/>(N=366, 6 variables)", body_style),
            Paragraph("Normalidad multivariada Mardia/Henze-Zirkler rechazada (p=0) &rarr; Puerta 3 activa <b>Traza de Pillai</b> robusta.", body_style),
            Paragraph("<b>PCA:</b> PC1 (50.41 %) + PC2 (24.65 %) = <b>75.06 %</b> varianza explicada. <b>MANOVA Pillai:</b> p=5.86e-19 (macro-categorías) y p=4.08e-49 (grupos).", body_style),
        ],
    ]
    t_lab = Table(tabla_lab, colWidths=[115, 185, 200])
    t_lab.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
        ("BOX", (0, 0), (-1, -1), 1, c_border),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, c_border),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t_lab)
    story.append(Spacer(1, 10))

    # ==========================================
    # SECCIÓN 8: CALIDAD, ISO 25010/25012, PSP Y SELLO TDL
    # ==========================================
    story.append(Paragraph("8. Aseguramiento de Calidad (IEEE 730, ISO/IEC 25010/25012, PSP y Sello TDL)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    tabla_calidad = [
        [Paragraph("<b>Norma / Artefacto</b>", body_style), Paragraph("<b>Métrica Medida Real</b>", body_style), Paragraph("<b>Criterio / Estado Sello TDL</b>", body_style)],
        [
            Paragraph("Plan SQA IEEE 730 &amp; CI/CD", body_style),
            Paragraph("7 corridas GH Actions (6 OK, 1 fallo reparado CRLF); <b>MTBF=526.38 h, MTTR=27.45 h</b>.", body_style),
            Paragraph("Disponibilidad real <b>95.04 %</b> (&ge; 95 %) · Cumple.", body_style),
        ],
        [
            Paragraph("ISO/IEC 25010 &amp; 25012", body_style),
            Paragraph("Calidad software promedio <b>9.63/10</b>; completitud analítica Gold <b>100.0 %</b> (0 nulos críticos).", body_style),
            Paragraph("Completitud Oro <b>100 %</b> (&ge; 95 %) · Cumple.", body_style),
        ],
        [
            Paragraph("Puerta 2 · Pruebas y Seguridad", body_style),
            Paragraph("<b>40 pruebas unitarias</b> (unittest), cobertura <b>76 %</b>, Ruff 0 errores, pip-audit y Gitleaks 0 secretos.", body_style),
            Paragraph("Cobertura <b>76 %</b> (&ge; 60 %) y <b>0 secretos</b> · Cumple.", body_style),
        ],
        [
            Paragraph("PSP, MoProSoft, CMMI &amp; Auditoría", body_style),
            Paragraph("<b>31.08 h</b> (1,865 min) registradas, <b>5 defectos</b> resueltos (45 min, 9 min prom.), auditoría interna AUD-01..05.", body_style),
            Paragraph("<b>0 hallazgos críticos abiertos</b> y tablero público activo.", body_style),
        ],
    ]
    t_cal = Table(tabla_calidad, colWidths=[140, 215, 145])
    t_cal.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECFDF5")),
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#10B981")),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, c_border),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t_cal)

    story.append(PageBreak())

    # ==========================================
    # SECCIÓN 9: MODELO DE NEGOCIO Y SOSTENIBILIDAD
    # ==========================================
    story.append(Paragraph("9. Modelo de Negocio, Tablero Público y Sostenibilidad", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "Para garantizar que el observatorio transcienda el ámbito académico y sirva a tomadores de decisiones, "
        "se construyó el tablero público interactivo en Streamlit (<code>tablero/app.py</code>) junto con el reporte ejecutivo para cliente "
        "(<code>docs/reporte-inteligencia-cliente.pdf</code>, 2 páginas) y un modelo de negocio de triple impacto:",
        body_style,
    ))

    tabla_negocio = [
        [Paragraph("<b>Segmento de Clientes</b>", body_style), Paragraph("<b>Propuesta de Valor Específica</b>", body_style), Paragraph("<b>Precio / Monetización (MXN)</b>", body_style)],
        [
            Paragraph("<b>Cámaras Empresariales</b><br/>(CANACINTRA, COPARMEX, CCE)", body_style),
            Paragraph("Boletines mensuales y alertas tempranas sobre equipos vulnerables para hasta 120 agremiados.", body_style),
            Paragraph("<b>$3,500 MXN/mes</b> (membresía institucional anual $38,000 MXN).", body_style),
        ],
        [
            Paragraph("<b>Proveedores de Internet</b><br/>(ISPs Regionales / Telcos)", body_style),
            Paragraph("Auditoría agregada de marcas de módems operando en cuentas PYME y alertas de reemplazo.", body_style),
            Paragraph("<b>$6,000 MXN/mes</b> por reporte sectorial y asesoría de actualización.", body_style),
        ],
        [
            Paragraph("<b>Sector Asegurador</b><br/>(Ciberseguros / Corredores)", body_style),
            Paragraph("Índices actuariales de exposición y riesgo tecnológico municipal vía API Gold/Parquet.", body_style),
            Paragraph("<b>$8,500 MXN/mes</b> suscripción corporativa de acceso analítico.", body_style),
        ],
        [
            Paragraph("<b>PYMES Individuales</b><br/>(Sector Químico Colima)", body_style),
            Paragraph("Tablero preventivo + reporte trimestral ejecutivo + lista de parcheo en 1 página.", body_style),
            Paragraph("<b>$350 MXN/mes</b> (acceso público básico $0 MXN bajo CC-BY-4.0).", body_style),
        ],
    ]
    t_neg = Table(tabla_negocio, colWidths=[140, 200, 160])
    t_neg.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
        ("BOX", (0, 0), (-1, -1), 1, c_border),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, c_border),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t_neg)

    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<b>Estructura Financiera y Costo de Operación Defendible:</b> El pipeline automatizado corre en GitHub Actions "
        "y el tablero público en Streamlit Community Cloud con <b>costo directo de infraestructura de $0 MXN/mes</b> "
        "(o <b>$320 MXN/mes</b> en VPS dedicado para clientes privados), más <b>$1,200 MXN/mes</b> estimados de "
        "curación y soporte quincenal (~2 horas técnicas). Con un costo operativo total de <b>$1,520 MXN/mes</b>, el "
        "<b>punto de equilibrio se alcanza desde el primer cliente institucional ($3,500 MXN/mes)</b> o 5 PYMES directas.",
        body_style,
    ))

    # ==========================================
    # SECCIÓN 10: RELATORÍA FINAL DE APRENDIZAJE
    # ==========================================
    story.append(Paragraph("10. Relatoría Final de Aprendizaje y Conclusiones", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph(
        "A lo largo del desarrollo de las cinco etapas del proyecto integrador (E0 a E4), se consolidaron aprendizajes fundamentales "
        "en la práctica profesional de la ingeniería de software y datos:",
        body_style,
    ))
    story.append(Paragraph(
        "1. <b>Del Monolito al Pipeline Desacoplado:</b> La evolución desde scripts iniciales hasta una arquitectura Medallion demostró "
        "que la modularidad es el único camino viable para construir software de datos auditable y mantenible.",
        bullet_style,
    ))
    story.append(Paragraph(
        "2. <b>La Medición Cuantitativa Derrota al Supuesto:</b> El profiling con <code>tracemalloc</code> y <code>time.perf_counter()</code> "
        "enseñó que la optimización prematura es peligrosa, pero que la optimización guiada por métricas (vectorización y Parquet) "
        "multiplica el rendimiento y reduce drásticamente el consumo de recursos.",
        bullet_style,
    ))
    story.append(Paragraph(
        "3. <b>La Ética como Restricción Arquitectónica:</b> La protección de la privacidad (Cero Datos Personales) no se logra con políticas "
        "declarativas en papel, sino implementando código de disociación y seudonimización antes de que los datos toquen las capas analíticas.",
        bullet_style,
    ))

    story.append(Spacer(1, 15))
    story.append(Paragraph(
        "<b>Conclusión Final:</b> El Observatorio de Ciberseguridad e Infraestructura PYME de Colima demuestra que la ciencia de datos "
        "y la ingeniería de software de calidad pueden articular soluciones tangibles para problemas regionales críticos. "
        "El proyecto queda completamente documentado, probado, optimizado y abierto a la comunidad bajo la etiqueta oficial <code>e4</code>.",
        ParagraphStyle("FinalCallout", parent=body_style, fontName="Helvetica-Bold", textColor=c_navy)
    ))

    # Construcción final del documento PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Reporte técnico ejecutivo compilado con éxito: {pdf_path} ({pdf_path.stat().st_size} bytes)")
    return pdf_path


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Compilar Reporte Técnico Final en PDF.")
    ap.add_argument("--salida", default=str(RAIZ_PROYECTO / "docs" / "reporte-final.pdf"))
    args = ap.parse_args(argv)

    compilar_reporte_pdf(Path(args.salida))
    return 0


if __name__ == "__main__":
    sys.exit(main())
