"""Pruebas unitarias para el tablero Streamlit y los generadores de reporte PDF."""
from __future__ import annotations

import ast
from pathlib import Path
import tempfile
import unittest

from src.publish.generar_reporte_cliente_pdf import compilar_reporte_cliente_pdf
from tablero.data_loader import cargar_tablas_observatorio, simular_lote_en_vivo

RAIZ = Path(__file__).resolve().parents[1]


class TestTableroStreamlit(unittest.TestCase):
    """Valida la carga de datos curados y la integridad sintáctica de tablero/app.py."""

    def test_cargar_tablas_observatorio(self):
        """Verifica que todas las tablas Gold, estadísticas y metadatos públicos carguen sin error."""
        datos = cargar_tablas_observatorio(RAIZ)
        claves_esperadas = [
            "series",
            "pronostico_modelos",
            "pronostico_futuro",
            "exp_2k",
            "exp_anova",
            "metricas_opt",
            "pca_proy",
            "pca_cargas",
            "manova",
            "denue_mun",
            "expo_geo",
            "cuarentena_silver",
            "cuarentena_denue",
            "res_series",
            "res_exp",
            "res_mv",
            "meta_pub",
        ]
        for clave in claves_esperadas:
            self.assertIn(clave, datos)

        self.assertEqual(len(datos["series"]), 366)
        self.assertEqual(len(datos["denue_mun"]), 10)
        self.assertEqual(int(datos["denue_mun"]["total_pymes"].sum()), 119)
        self.assertEqual(datos["meta_pub"]["licencia"]["identificador_spdx"], "CC-BY-4.0")

    def test_simular_lote_en_vivo_puerta_pandera(self):
        """Verifica que la demo en vivo apruebe registros válidos y envíe el corrupto a cuarentena."""
        datos = cargar_tablas_observatorio(RAIZ)
        actualizado, validos, cuarentena = simular_lote_en_vivo(datos["series"])
        self.assertEqual(len(validos), 3)
        self.assertEqual(len(cuarentena), 1)
        self.assertIn("motivo_cuarentena", cuarentena.columns)
        self.assertEqual(len(actualizado), len(datos["series"]) + 3)

    def test_sintaxis_app_streamlit(self):
        """Verifica que tablero/app.py sea válido sintácticamente y contenga la marca Sello TDL."""
        app_path = RAIZ / "tablero" / "app.py"
        self.assertTrue(app_path.exists())
        fuente = app_path.read_text(encoding="utf-8")
        ast.parse(fuente, filename=str(app_path))
        self.assertIn("Sello TDL", fuente)
        self.assertIn("Diego Vargas Pérez Arce", fuente)


class TestReporteInteligenciaCliente(unittest.TestCase):
    """Valida la compilación estricta de 2 páginas de docs/reporte-inteligencia-cliente.pdf."""

    def test_compilar_reporte_cliente_dos_paginas(self):
        """Compila en ruta temporal y verifica cabecera PDF y exactamente 2 páginas."""
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "reporte-inteligencia-cliente.pdf"
            res, num_paginas = compilar_reporte_cliente_pdf(salida)
            self.assertTrue(res.exists())
            self.assertEqual(num_paginas, 2)
            self.assertGreater(res.stat().st_size, 5000)
            with open(res, "rb") as f:
                self.assertEqual(f.read(5), b"%PDF-")
