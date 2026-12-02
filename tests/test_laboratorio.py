"""Pruebas automatizadas para el laboratorio estadístico (E1, E2, E3)."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

import numpy as np

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_PROYECTO))

from laboratorio.mod_01_series_tiempo import _metricas_error
from laboratorio.mod_03_multivariado import prueba_mardia_y_hz


class TestLaboratorioEstadistico(unittest.TestCase):
    """Verifica existencia de artefactos estadísticos, notebooks y funciones matemáticas."""

    def test_metricas_error_pronostico(self):
        y_real = np.array([10.0, 20.0, 30.0])
        y_pred = np.array([12.0, 18.0, 33.0])
        m = _metricas_error(y_real, y_pred)
        self.assertAlmostEqual(m["MAE"], 2.333, places=3)
        self.assertGreater(m["RMSE"], 0.0)
        self.assertGreater(m["MAPE_pct"], 0.0)

    def test_prueba_mardia_y_henze_zirkler_normal(self):
        rng = np.random.default_rng(123)
        X = rng.normal(size=(120, 5))
        res = prueba_mardia_y_hz(X)
        self.assertIn("henze_zirkler_hz", res)
        self.assertIn("mardia_asimetria_b1p", res)
        self.assertEqual(len(res["mahalanobis_d2"]), 120)
        self.assertGreater(res["henze_zirkler_p"], 0.01)

    def test_artefactos_notebooks_figuras_y_gold_existen(self):
        esperados = [
            RAIZ_PROYECTO / "laboratorio" / "01_series_tiempo.ipynb",
            RAIZ_PROYECTO / "laboratorio" / "02_experimento_factorial.ipynb",
            RAIZ_PROYECTO / "laboratorio" / "03_multivariado_pca_manova.ipynb",
            RAIZ_PROYECTO / "docs" / "figuras" / "01_descomposicion_serie.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "01_acf_pacf_ccf.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "01_comparativa_pronostico.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "01_residuos_diagnostico.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "02_efectos_interaccion.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "02_residuos_anova.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "03_matriz_correlacion.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "03_mahalanobis_qq.png",
            RAIZ_PROYECTO / "docs" / "figuras" / "03_pca_sedimentacion_biplot.png",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_pronostico_modelos.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_pronostico_futuro.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_series_resumen.json",
            RAIZ_PROYECTO / "data" / "gold" / "experimento_2k_corridas.csv",
            RAIZ_PROYECTO / "data" / "gold" / "experimento_anova_resumen.csv",
            RAIZ_PROYECTO / "data" / "gold" / "experimento_diseno_fraccionado.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_experimento_resumen.json",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_covarianza.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_correlacion.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_pca_cargas.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_pca_proyeccion.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_manova.csv",
            RAIZ_PROYECTO / "data" / "gold" / "estadistica_multivariado_resumen.json",
        ]
        for ruta in esperados:
            self.assertTrue(ruta.exists(), f"Falta artefacto estadístico: {ruta}")
            self.assertGreater(ruta.stat().st_size, 0, f"Artefacto vacío: {ruta}")

        meta_s = json.loads((RAIZ_PROYECTO / "data" / "gold" / "estadistica_series_resumen.json").read_text(encoding="utf-8"))
        self.assertTrue(meta_s["puerta3_ruido_blanco"])


if __name__ == "__main__":
    unittest.main()
