"""Pruebas unitarias automatizadas para optimizaciones E3 y dataset publicado."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_PROYECTO / "src"))
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "bronze"))
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "silver"))
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "gold"))

import pandas as pd

from benchmark.benchmark_optimizacion import (
    benchmark_almacenamiento_e_io,
    benchmark_discretizacion,
    benchmark_discretizacion_gold,
    benchmark_memoria_dataframe,
)
from common import RAIZ
from calidad import (
    esquema_silver,
    esquema_gold,
    optimizar_tipos_gold,
)
from limpieza import discretizar_cvss, discretizar_cvss_vectorizado
from publish.generar_reporte_pdf import compilar_reporte_pdf
from publish.publicar_dataset import publicar_datasets
from series import (
    _discretizar_riesgo_mensual,
    _discretizar_riesgo_mensual_vectorizado,
)


class TestOptimizacionPipeline(unittest.TestCase):
    """Verifica paridad numérica, algoritmos vectorizados y reducción de memoria."""

    def test_paridad_discretizacion_cvss_vectorizada(self):
        """Verifica que discretizar_cvss_vectorizado produzca idénticos resultados a la versión escalar."""
        scores = pd.Series([0.0, 1.5, 3.9, 4.0, 6.9, 7.0, 8.9, 9.0, 10.0])
        escalar = scores.apply(discretizar_cvss)
        vectorizado = discretizar_cvss_vectorizado(scores)
        self.assertTrue((escalar == vectorizado).all())
        self.assertEqual(list(vectorizado.iloc[0:4]), ["Bajo", "Bajo", "Bajo", "Medio"])
        self.assertEqual(vectorizado.iloc[-1], "Critico")

    def test_paridad_discretizacion_riesgo_mensual_gold(self):
        """Verifica paridad del clasificador de riesgo mensual con np.select frente al apply original."""
        df_dummy = pd.DataFrame(
            [
                {"total_cves": 0, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 0, "cvss_max": 0.0},
                {"total_cves": 5, "conteo_kev_catalogo": 0, "conteo_kev": 1, "cves_criticos": 0, "cvss_max": 6.5},
                {"total_cves": 8, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 2, "cvss_max": 7.5},
                {"total_cves": 3, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 0, "cvss_max": 9.2},
                {"total_cves": 12, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 0, "cvss_max": 5.0},
                {"total_cves": 4, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 0, "cvss_max": 5.5},
                {"total_cves": 2, "conteo_kev_catalogo": 0, "conteo_kev": 0, "cves_criticos": 0, "cvss_max": 3.2},
            ]
        )
        escalar = df_dummy.apply(_discretizar_riesgo_mensual, axis=1)
        vectorizado = _discretizar_riesgo_mensual_vectorizado(df_dummy)

        self.assertTrue((escalar == vectorizado).all())
        self.assertEqual(
            list(vectorizado),
            ["Sin_Exposicion", "Critico", "Critico", "Critico", "Alto", "Medio", "Bajo"],
        )

    def test_lru_cache_esquemas(self):
        """Verifica que la función con caché LRU reutilice instancias de esquemas sin re-compilarlas."""
        grupos = ["modems_red", "camaras_ip"]
        s1 = esquema_silver(grupos)
        s2 = esquema_silver(grupos)
        self.assertIs(s1, s2)

        g1 = esquema_gold(grupos)
        g2 = esquema_gold(grupos)
        self.assertIs(g1, g2)

    def test_optimizacion_tipos_reduce_memoria(self):
        """Verifica que optimizar_tipos_gold reduzca efectivamente la huella en memoria RAM."""
        df_test = pd.DataFrame(
            {
                "grupo": ["modems_red"] * 100,
                "macro_categoria": ["Infraestructura_Red"] * 100,
                "trimestre": ["Q1"] * 100,
                "nivel_riesgo_mensual": ["Bajo"] * 100,
                "anio": [2022] * 100,
                "mes_num": [1] * 100,
                "total_cves": [5] * 100,
                "cves_criticos": [0] * 100,
                "cves_altos": [1] * 100,
                "cves_medios": [2] * 100,
                "cves_bajos": [2] * 100,
                "conteo_kev": [0] * 100,
                "conteo_kev_catalogo": [0] * 100,
                "conteo_ransomware": [0] * 100,
                "total_cves_tratado": [5.0] * 100,
                "cvss_promedio": [5.5] * 100,
                "cvss_max": [7.2] * 100,
                "total_cves_minmax": [0.5] * 100,
                "cvss_promedio_minmax": [0.5] * 100,
                "total_cves_zscore": [0.0] * 100,
                "cvss_promedio_zscore": [0.0] * 100,
            }
        )
        mem_original = df_test.memory_usage(deep=True).sum()
        df_opt = optimizar_tipos_gold(df_test)
        mem_opt = df_opt.memory_usage(deep=True).sum()

        self.assertLess(mem_opt, mem_original)
        self.assertEqual(df_opt["grupo"].dtype.name, "category")
        self.assertEqual(df_opt["total_cves_tratado"].dtype.name, "float32")


class TestDatasetPublico(unittest.TestCase):
    """Verifica la existencia, estructura e integridad de los datasets publicados y su datasheet."""

    def setUp(self):
        self.pub_dir = RAIZ / "data" / "public"
        self.docs_e3 = RAIZ / "docs" / "E3"

    def test_existencia_archivos_publicados(self):
        """Verifica que todos los archivos publicados en CSV y Parquet existan."""
        esperados = [
            "observatorio_pymes_ciberseguridad_colima.csv",
            "observatorio_pymes_ciberseguridad_colima.parquet",
            "observatorio_pymes_geoespacial_colima.csv",
            "observatorio_pymes_geoespacial_colima.parquet",
            "observatorio_pymes_municipios_riesgo.csv",
            "observatorio_pymes_municipios_riesgo.parquet",
            "metadata.json",
            "LICENSE.txt",
        ]
        for nom in esperados:
            p = self.pub_dir / nom
            self.assertTrue(p.exists(), f"Falta archivo publicado: {nom}")
            self.assertGreater(p.stat().st_size, 0, f"Archivo vacío: {nom}")

    def test_integridad_parquet_y_paridad_csv(self):
        """Verifica que los archivos Parquet se lean correctamente y tengan igual número de filas que el CSV."""
        parejas = [
            ("observatorio_pymes_ciberseguridad_colima.csv", "observatorio_pymes_ciberseguridad_colima.parquet", 366),
            ("observatorio_pymes_geoespacial_colima.csv", "observatorio_pymes_geoespacial_colima.parquet", 119),
            ("observatorio_pymes_municipios_riesgo.csv", "observatorio_pymes_municipios_riesgo.parquet", 10),
        ]
        for f_csv, f_pq, n_filas in parejas:
            df_csv = pd.read_csv(self.pub_dir / f_csv)
            df_pq = pd.read_parquet(self.pub_dir / f_pq)
            self.assertEqual(len(df_csv), n_filas)
            self.assertEqual(len(df_pq), n_filas)
            self.assertEqual(list(df_csv.columns), list(df_pq.columns))

    def test_metadatos_json_y_hashes_sha256(self):
        """Verifica que metadata.json sea válido y sus hashes SHA-256 coincidan con los archivos en disco."""
        meta_path = self.pub_dir / "metadata.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8"))

        self.assertEqual(meta["licencia"]["identificador_spdx"], "CC-BY-4.0")
        self.assertEqual(meta["cobertura_geografica"]["entidad_federativa"], "Colima")
        self.assertEqual(len(meta["cobertura_geografica"]["municipios"]), 10)

        for item in meta["inventario_archivos"]:
            ruta = self.pub_dir / item["archivo"]
            self.assertTrue(ruta.exists())
            h_real = hashlib.sha256(ruta.read_bytes()).hexdigest()
            self.assertEqual(item["sha256"], h_real, f"Discrepancia de SHA-256 en {item['archivo']}")

    def test_cero_datos_personales_dataset_geoespacial(self):
        """Verifica que el dataset geoespacial publicado cumpla estrictamente Cero Datos Personales."""
        df_geo = pd.read_csv(self.pub_dir / "observatorio_pymes_geoespacial_colima.csv")
        columnas_prohibidas = {"nom_estab", "raz_social", "telefono", "correoelec", "nom_vial", "numero_ext"}
        interseccion = columnas_prohibidas.intersection(set(df_geo.columns))
        self.assertEqual(len(interseccion), 0, f"Columnas sensibles encontradas: {interseccion}")
        self.assertTrue(df_geo["pyme_id"].str.startswith("PYME-DIST-COL-").all())

    def test_datasheet_for_datasets_cumple_estandares(self):
        """Verifica que docs/E3/datasheet.md contenga las secciones clave de Gebru et al. (2021)."""
        ds_path = self.docs_e3 / "datasheet.md"
        self.assertTrue(ds_path.exists(), "Falta docs/E3/datasheet.md")
        contenido = ds_path.read_text(encoding="utf-8")

        secciones_requeridas = [
            "Motivación",
            "Composición",
            "Proceso de Recolección",
            "Preprocesamiento",
            "Casos de Uso Recomendados",
            "Distribución",
            "Mantenimiento",
        ]
        for sec in secciones_requeridas:
            self.assertIn(sec, contenido, f"Falta sección en Datasheet: {sec}")


class TestBenchmarkYMetricas(unittest.TestCase):
    """Verifica que las métricas de benchmark antes vs después se hayan generado y guarden coherencia."""

    def test_metricas_benchmark_generadas(self):
        """Verifica la existencia y contenido de metricas_optimizacion.csv y .json en Capa Oro."""
        ruta_csv = RAIZ / "data" / "gold" / "metricas_optimizacion.csv"
        ruta_json = RAIZ / "data" / "gold" / "metricas_optimizacion.json"

        self.assertTrue(ruta_csv.exists(), "Falta data/gold/metricas_optimizacion.csv")
        self.assertTrue(ruta_json.exists(), "Falta data/gold/metricas_optimizacion.json")

        df_met = pd.read_csv(ruta_csv)
        self.assertGreater(len(df_met), 0)
        self.assertIn("dimension", df_met.columns)
        self.assertIn("mejora_pct", df_met.columns)

    def test_funciones_benchmark_rapido(self):
        """Verifica ejecución unitaria de funciones de benchmarking sobre datos reales."""
        res_cvss = benchmark_discretizacion(n_repeticiones=2)
        res_gold = benchmark_discretizacion_gold(n_repeticiones=2)
        res_mem = benchmark_memoria_dataframe()
        res_io = benchmark_almacenamiento_e_io()

        self.assertTrue(res_cvss["paridad_exacta"])
        self.assertTrue(res_gold["paridad_exacta"])
        self.assertTrue(all(item["ahorro_memoria_pct"] > 0 for item in res_mem))
        self.assertGreater(len(res_io), 0)

    def test_publicar_datasets_temporal(self):
        """Verifica publicación curada con hashes SHA-256 deterministas LF en carpeta temporal."""
        with tempfile.TemporaryDirectory() as tmp:
            meta = publicar_datasets(carpeta_public=Path(tmp))
            self.assertEqual(meta["licencia"]["identificador_spdx"], "CC-BY-4.0")
            self.assertEqual(len(meta["inventario_archivos"]), 6)
            for item in meta["inventario_archivos"]:
                ruta = Path(tmp) / item["archivo"]
                self.assertTrue(ruta.exists())
                self.assertEqual(item["sha256"], hashlib.sha256(ruta.read_bytes()).hexdigest())


class TestEntregaFinalE4(unittest.TestCase):
    """Verifica los artefactos de la Entrega Final E4 (Demo Day, Pitch y Reporte Ejecutivo)."""

    def test_compilar_reporte_pdf_temporal(self):
        """Verifica que ReportLab compile un PDF válido en ruta temporal."""
        with tempfile.TemporaryDirectory() as tmp:
            salida_pdf = Path(tmp) / "reporte_test.pdf"
            res = compilar_reporte_pdf(salida_pdf)
            self.assertTrue(res.exists())
            self.assertGreater(res.stat().st_size, 5000)
            with open(res, "rb") as f:
                self.assertEqual(f.read(5), b"%PDF-")

    def test_entregables_e4_existen(self):
        """Verifica la existencia de todos los documentos y artefactos de E4."""
        archivos_e4 = [
            RAIZ / "docs" / "reporte-final.pdf",
            RAIZ / "docs" / "reporte-final.md",
            RAIZ / "docs" / "reporte-inteligencia-cliente.pdf",
            RAIZ / "docs" / "relatoria-final-E4.md",
            RAIZ / "docs" / "E4" / "ENTREGA.md",
            RAIZ / "docs" / "E4" / "PITCH.md",
            RAIZ / "docs" / "E4" / "guion-video.md",
            RAIZ / "docs" / "E4" / "demo-en-vivo.md",
            RAIZ / "docs" / "E4" / "preguntas-frecuentes-jurado.md",
            RAIZ / "docs" / "E4" / "diapositivas.html",
            RAIZ / "tablero" / "app.py",
            RAIZ / "data" / "gold" / "diccionario.md",
        ]
        for ruta in archivos_e4:
            self.assertTrue(ruta.exists(), f"Falta entregable E4: {ruta.name}")
            self.assertGreater(ruta.stat().st_size, 0, f"Entregable vacío: {ruta.name}")

    def test_reporte_pdf_valido(self):
        """Verifica que el PDF del reporte final tenga tamaño adecuado y cabecera estándar de PDF."""
        pdf_path = RAIZ / "docs" / "reporte-final.pdf"
        self.assertTrue(pdf_path.exists())
        self.assertGreater(pdf_path.stat().st_size, 5000)
        with open(pdf_path, "rb") as f:
            cabecera = f.read(5)
            self.assertEqual(cabecera, b"%PDF-")


if __name__ == "__main__":
    unittest.main()
