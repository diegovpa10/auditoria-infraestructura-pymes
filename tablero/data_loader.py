"""Funciones de carga de datos curados (Capa Oro y Pública) para el tablero Streamlit."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import pandas as pd

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]


def simular_lote_en_vivo(df_series: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Simula un lote nuevo (3 registros válidos + 1 anómalo) pasando la Puerta Pandera."""
    if str(RAIZ_PROYECTO) not in sys.path:
        sys.path.insert(0, str(RAIZ_PROYECTO))
    from src.silver.calidad import esquema_gold, validar_con_cuarentena

    grupos_validos = tuple(sorted(df_series["grupo"].unique().tolist()))
    plantilla = df_series[df_series["periodo"] == df_series["periodo"].max()].head(4).copy().reset_index(drop=True)

    # 3 registros válidos para nuevo periodo 2026-12
    for i in range(min(3, len(plantilla))):
        plantilla.loc[i, "periodo"] = "2026-12"
        plantilla.loc[i, "anio"] = 2026
        plantilla.loc[i, "mes_num"] = 12
        plantilla.loc[i, "trimestre"] = "Q4"
        plantilla.loc[i, "total_cves"] = int(plantilla.loc[i, "total_cves"]) + (12 if i == 0 else 4)
        plantilla.loc[i, "id_linaje"] = f"demo-vivo-202612-{i}"

    # 1 registro deliberadamente corrupto para probar rechazo hacia cuarentena
    if len(plantilla) >= 4:
        plantilla.loc[3, "periodo"] = "2026-99"
        plantilla.loc[3, "total_cves"] = -5
        plantilla.loc[3, "cvss_promedio"] = 14.5
        plantilla.loc[3, "id_linaje"] = "demo-vivo-corrupto"

    validos, cuarentena = validar_con_cuarentena(
        plantilla,
        esquema_gold(grupos_validos),
        etapa="demo_vivo_tablero",
    )
    actualizado = pd.concat([df_series, validos], ignore_index=True)
    return actualizado, validos, cuarentena


def cargar_tablas_observatorio(raiz: Path | None = None) -> dict:
    """Carga los datasets Gold/Public y resúmenes estadísticos sin acoplamiento a UI."""
    base = raiz or RAIZ_PROYECTO
    gold = base / "data" / "gold"
    pub = base / "data" / "public"
    cuarentena = base / "data" / "cuarentena"

    series = pd.read_csv(gold / "series_mensuales.csv")
    pronostico_modelos = pd.read_csv(gold / "estadistica_pronostico_modelos.csv")
    pronostico_futuro = pd.read_csv(gold / "estadistica_pronostico_futuro.csv")
    exp_2k = pd.read_csv(gold / "experimento_2k_corridas.csv")
    exp_anova = pd.read_csv(gold / "experimento_anova_resumen.csv")
    metricas_opt = pd.read_csv(gold / "metricas_optimizacion.csv")
    pca_proy = pd.read_csv(gold / "estadistica_pca_proyeccion.csv")
    pca_cargas = pd.read_csv(gold / "estadistica_pca_cargas.csv")
    manova = pd.read_csv(gold / "estadistica_manova.csv")
    denue_mun = pd.read_csv(gold / "denue_municipios_colima.csv")
    expo_geo = pd.read_csv(gold / "exposicion_geo_tecnologica.csv")

    cuar_silver = pd.read_csv(cuarentena / "cuarentena_silver.csv") if (cuarentena / "cuarentena_silver.csv").exists() else pd.DataFrame()
    cuar_denue = pd.read_csv(cuarentena / "cuarentena_denue.csv") if (cuarentena / "cuarentena_denue.csv").exists() else pd.DataFrame()

    res_series = json.loads((gold / "estadistica_series_resumen.json").read_text(encoding="utf-8"))
    res_exp = json.loads((gold / "estadistica_experimento_resumen.json").read_text(encoding="utf-8"))
    res_mv = json.loads((gold / "estadistica_multivariado_resumen.json").read_text(encoding="utf-8"))
    meta_pub = json.loads((pub / "metadata.json").read_text(encoding="utf-8"))

    return {
        "series": series,
        "pronostico_modelos": pronostico_modelos,
        "pronostico_futuro": pronostico_futuro,
        "exp_2k": exp_2k,
        "exp_anova": exp_anova,
        "metricas_opt": metricas_opt,
        "pca_proy": pca_proy,
        "pca_cargas": pca_cargas,
        "manova": manova,
        "denue_mun": denue_mun,
        "expo_geo": expo_geo,
        "cuarentena_silver": cuar_silver,
        "cuarentena_denue": cuar_denue,
        "res_series": res_series,
        "res_exp": res_exp,
        "res_mv": res_mv,
        "meta_pub": meta_pub,
    }
