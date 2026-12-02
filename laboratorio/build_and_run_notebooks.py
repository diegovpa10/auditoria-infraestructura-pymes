"""Construye y ejecuta los 3 notebooks reproducibles en laboratorio/ usando nbformat y nbclient."""
from __future__ import annotations

from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

LAB_DIR = Path(__file__).resolve().parent


def _crear_nb(celdas: list[tuple[str, str]]) -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    for tipo, contenido in celdas:
        if tipo == "md":
            nb.cells.append(nbf.v4.new_markdown_cell(contenido.strip()))
        else:
            nb.cells.append(nbf.v4.new_code_cell(contenido.strip()))
    nb.metadata["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }
    return nb


def main() -> None:
    # 1. Notebook 01: Series de Tiempo
    nb1 = _crear_nb([
        ("md", """# Laboratorio Estadístico E1 · Series de Tiempo y Pronóstico
**Proyecto:** Observatorio de Exposición Digital de PYMES (Colima)
**Materia:** Análisis Estadístico para Ciencia de Datos (Unidad 3)
**Objetivo:** Descomposición, prueba ADF, ACF/PACF, correlación cruzada, competencia de 4 modelos (SES, Holt, Holt-Winters, ARIMA) y validación de residuos (Puerta de Calidad 3)."""),
        ("code", """import sys
from pathlib import Path
import pandas as pd
from IPython.display import display, Image

RAIZ = Path.cwd().parent if Path.cwd().name == "laboratorio" else Path.cwd()
sys.path.insert(0, str(RAIZ))

from laboratorio.mod_01_series_tiempo import ejecutar_analisis_series_tiempo

resumen = ejecutar_analisis_series_tiempo()
print("Periodo:", resumen["periodo_inicio"], "->", resumen["periodo_fin"], "| N =", resumen["n_meses"], "meses")
print("Descomposición justificada:", resumen["descomposicion_elegida"],
      f"(Err aditivo={resumen['err_resid_aditivo']} vs mult={resumen['err_resid_multiplicativo']})")
print(f"ADF original: stat={resumen['adf_original_stat']}, p={resumen['adf_original_pvalue']}")
print(f"ADF 1ra dif : stat={resumen['adf_diff1_stat']}, p={resumen['adf_diff1_pvalue']}")
print(f"CCF(lag=0) Total CVEs vs Críticos: r={resumen['ccf_lag0']}")"""),
        ("code", """# Comparativa Out-of-Sample (últimos 12 meses) y Modelo Ganador
df_mod = pd.read_csv(RAIZ / "data" / "gold" / "estadistica_pronostico_modelos.csv")
display(df_mod)

print("\\n--- Puerta de Calidad 3 (Validación de Residuos del Ganador) ---")
print(f"Modelo ganador: {resumen['modelo_ganador']}")
print(f"Prueba Ljung-Box lag=6  p-valor: {resumen['ljung_box_p_lag6']}")
print(f"Prueba Ljung-Box lag=12 p-valor: {resumen['ljung_box_p_lag12']} (> 0.05 => ruido blanco: {resumen['puerta3_ruido_blanco']})")
print(f"Estabilidad de varianza (Levene): p={resumen['varianza_levene_p']}")"""),
        ("code", """# Pronóstico a 6 meses con Intervalo de Confianza del 95%
df_fut = pd.read_csv(RAIZ / "data" / "gold" / "estadistica_pronostico_futuro.csv")
display(df_fut)

for fig_name in [
    "01_descomposicion_serie.png",
    "01_acf_pacf_ccf.png",
    "01_comparativa_pronostico.png",
    "01_residuos_diagnostico.png",
]:
    display(Image(filename=str(RAIZ / "docs" / "figuras" / fig_name), width=750))"""),
    ])

    # 2. Notebook 02: Experimento Factorial
    nb2 = _crear_nb([
        ("md", """# Laboratorio Estadístico E2 · Diseño de Experimentos Factorial (Ruta Ingeniería)
**Proyecto:** Observatorio de Exposición Digital de PYMES (Colima)
**Materia:** Análisis Estadístico para Ciencia de Datos (Unidad 4)
**Objetivo:** Diseño factorial $2^3$ aleatorizado con 3 réplicas por tratamiento, diseño $3\\times 3$ con ANOVA de dos vías e interacción, matriz $2^4$ vs $2^{4-1}$ fraccionado, validación de residuos (Puerta 3) y corrida de confirmación."""),
        ("code", """import sys
from pathlib import Path
import pandas as pd
from IPython.display import display, Image

RAIZ = Path.cwd().parent if Path.cwd().name == "laboratorio" else Path.cwd()
sys.path.insert(0, str(RAIZ))

from laboratorio.mod_02_experimento_factorial import ejecutar_experimento_factorial

res_exp = ejecutar_experimento_factorial()
print("Corridas 2^3:", res_exp["n_corridas_2k"], "| Corridas 3x3:", res_exp["n_corridas_3x3"])
print("Combinación óptima:", res_exp["combinacion_optima"])
print(f"Media predicha óptima: {res_exp['media_predicha_optima_ms']} ms")
print(f"Corrida de confirmación (n=5): {res_exp['confirmacion_media_ms']} ± {res_exp['confirmacion_de_ms']} ms")"""),
        ("code", """print("--- ANOVA Factorial 2^3 (con bloques por réplica) ---")
display(pd.DataFrame(res_exp["anova_2k"]))

print("--- ANOVA Dos Vías con Interacción (3x3: Formato I/O x Escala de Datos) ---")
display(pd.DataFrame(res_exp["anova_3x3"]))

print("--- Matriz Completa 2^4 vs Fraccionado 2^{4-1} (Generador D = ABC, Ahorro 50%) ---")
df_frac = pd.read_csv(RAIZ / "data" / "gold" / "experimento_diseno_fraccionado.csv")
display(df_frac)"""),
        ("code", """print("--- Validación de Supuestos sobre Residuos (Puerta 3) ---")
print(f"Shapiro-Wilk p={res_exp['shapiro_resid_p']} | Levene homocedasticidad p={res_exp['levene_resid_p']} | Durbin-Watson={res_exp['durbin_watson']}")
for fig_name in ["02_efectos_interaccion.png", "02_residuos_anova.png"]:
    display(Image(filename=str(RAIZ / "docs" / "figuras" / fig_name), width=750))"""),
    ])

    # 3. Notebook 03: Multivariado PCA y MANOVA
    nb3 = _crear_nb([
        ("md", r"""# Laboratorio Estadístico E3 · Estadística Multivariada, PCA y MANOVA
**Proyecto:** Observatorio de Exposición Digital de PYMES (Colima)
**Materia:** Análisis Estadístico para Ciencia de Datos (Unidad 5)
**Objetivo:** Matriz de covarianzas/correlaciones ($\ge 5$ variables), Puerta 3 (Mardia/Henze-Zirkler + Mahalanobis Q-Q), PCA estandarizado con biplot y MANOVA (Wilks / Pillai)."""),
        ("code", """import sys
from pathlib import Path
import pandas as pd
from IPython.display import display, Image

RAIZ = Path.cwd().parent if Path.cwd().name == "laboratorio" else Path.cwd()
sys.path.insert(0, str(RAIZ))

from laboratorio.mod_03_multivariado import ejecutar_analisis_multivariado

res_mv = ejecutar_analisis_multivariado()
print("Observaciones:", res_mv["n_observaciones"], "| Variables:", res_mv["variables"])
print("Puerta 3 - Normalidad Multivariada:", res_mv["normalidad_multivariada"])
print("Método robusto aplicado:", res_mv["metodo_robusto_aplicado"])"""),
        ("code", """print("--- Matriz de Correlaciones ---")
display(pd.read_csv(RAIZ / "data" / "gold" / "estadistica_correlacion.csv", index_col=0))

print("--- Cargas del PCA Estandarizado ---")
display(pd.read_csv(RAIZ / "data" / "gold" / "estadistica_pca_cargas.csv", index_col=0))

print("--- Resultados MANOVA (Macro-Categorías y Grupos Tecnológicos) ---")
display(pd.read_csv(RAIZ / "data" / "gold" / "estadistica_manova.csv"))"""),
        ("code", """for fig_name in [
    "03_matriz_correlacion.png",
    "03_mahalanobis_qq.png",
    "03_pca_sedimentacion_biplot.png",
]:
    display(Image(filename=str(RAIZ / "docs" / "figuras" / fig_name), width=750))"""),
    ])

    notebooks = [
        ("01_series_tiempo.ipynb", nb1),
        ("02_experimento_factorial.ipynb", nb2),
        ("03_multivariado_pca_manova.ipynb", nb3),
    ]
    for nombre, nb in notebooks:
        ruta = LAB_DIR / nombre
        client = NotebookClient(nb, timeout=300, kernel_name="python3", resources={"metadata": {"path": str(LAB_DIR)}})
        client.execute()
        with open(ruta, "w", encoding="utf-8", newline="\n") as f:
            nbf.write(nb, f)
        print(f"[OK] Notebook ejecutado y guardado: {ruta}")


if __name__ == "__main__":
    main()
