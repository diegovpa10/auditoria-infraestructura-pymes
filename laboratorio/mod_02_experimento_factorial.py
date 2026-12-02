"""Módulo Estadístico E2: Diseño de Experimentos (Factorial 2^3, ANOVA 3x3, 2^4 vs 2^{4-1}).

Ejecuta un experimento controlado Ruta Ingeniería en un directorio temporal aislado
sobre copias locales del dataset Silver/Gold (sin tocar la red ni alterar datos).
Valida supuestos de residuos (Puerta 3) y ejecuta corrida de confirmación.
"""
from __future__ import annotations

import itertools
import json
import sys
import tempfile
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.stattools import durbin_watson

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_PROYECTO / "src"))
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "bronze"))
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "silver"))

from common import RAIZ  # noqa: E402
from calidad import _esquema_silver_cached, esquema_silver  # noqa: E402
from limpieza import discretizar_cvss, discretizar_cvss_vectorizado  # noqa: E402


def _ejecutar_corrida_2k(
    df_base: pd.DataFrame,
    grupos: list[str],
    vectorizacion: str,
    cache_esquemas: str,
    formato_io: str,
    tmp_dir: Path,
    idx_corrida: int,
) -> tuple[float, int, float]:
    """Ejecuta una corrida experimental aislada y retorna (tiempo_ms, bytes, error_pct)."""
    errores = 0
    df = df_base.copy()
    if cache_esquemas == "Sin_Cache":
        _esquema_silver_cached.cache_clear()

    t0 = time.perf_counter()
    try:
        # 1. Transformación
        if vectorizacion == "Apply":
            df["severidad_discreta"] = df["cvss_base"].apply(discretizar_cvss)
        else:
            df["severidad_discreta"] = discretizar_cvss_vectorizado(df["cvss_base"])

        # 2. Validación de esquema Pandera
        esquema = esquema_silver(tuple(grupos))
        esquema.validate(df, lazy=True)

        # 3. Persistencia y lectura de verificación
        if formato_io == "CSV":
            ruta = tmp_dir / f"exp_{idx_corrida}.csv"
            df.to_csv(ruta, index=False, lineterminator="\n")
            _ = pd.read_csv(ruta)
        else:
            ruta = tmp_dir / f"exp_{idx_corrida}.parquet"
            df.to_parquet(ruta, index=False, compression="snappy")
            _ = pd.read_parquet(ruta)
        tam_bytes = int(ruta.stat().st_size)
    except Exception:
        errores += 1
        tam_bytes = 0

    tiempo_ms = (time.perf_counter() - t0) * 1000.0
    error_pct = 100.0 if errores > 0 else 0.0
    return round(tiempo_ms, 3), tam_bytes, error_pct


def ejecutar_experimento_factorial(
    ruta_silver: Path | None = None,
    dir_salida_gold: Path | None = None,
    dir_figuras: Path | None = None,
    n_replicas_2k: int = 3,
    seed: int = 42,
) -> dict:
    """Ejecuta el diseño 2^3, ANOVA 3x3 con interacción, matriz 2^4 vs 2^{4-1} y confirmación."""
    ruta_silver = ruta_silver or (RAIZ / "data" / "silver" / "vulnerabilidades.csv")
    dir_salida_gold = dir_salida_gold or (RAIZ / "data" / "gold")
    dir_figuras = dir_figuras or (RAIZ / "docs" / "figuras")
    dir_salida_gold.mkdir(parents=True, exist_ok=True)
    dir_figuras.mkdir(parents=True, exist_ok=True)

    df_orig = pd.read_csv(ruta_silver)
    df_orig["published"] = pd.to_datetime(df_orig["published"])
    df_orig["last_modified"] = pd.to_datetime(df_orig["last_modified"])
    df_orig["kev_date_added"] = pd.to_datetime(df_orig["kev_date_added"])
    grupos = sorted(df_orig["grupo"].unique().tolist())

    # Multiplicamos a 5x (~10,120 filas) manteniendo unicidad (grupo, cve_id) para Pandera
    bloques_5x = []
    for b in range(5):
        parte = df_orig.copy()
        if b > 0:
            parte["cve_id"] = [f"CVE-{2020 + b}-{10000 + i:05d}" for i in range(len(parte))]
        bloques_5x.append(parte)
    df_5x = pd.concat(bloques_5x, ignore_index=True)

    # ==========================================================
    # 1. EXPERIMENTO FACTORIAL 2^3 CON BLOQUES (RÉPLICAS) Y ALEATORIZACIÓN
    # ==========================================================
    niveles = list(
        itertools.product(
            ["Apply", "NumPy_Select"],
            ["Sin_Cache", "Con_LRU_Cache"],
            ["CSV", "Parquet_Snappy"],
        )
    )
    rng = np.random.default_rng(seed)
    corridas_2k = []
    corrida_id = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for rep in range(1, n_replicas_2k + 1):
            orden = rng.permutation(len(niveles))
            for idx in orden:
                corrida_id += 1
                vec, cache, fmt = niveles[int(idx)]
                t_ms, tam_b, err = _ejecutar_corrida_2k(df_5x, grupos, vec, cache, fmt, tmp_dir, corrida_id)
                corridas_2k.append(
                    {
                        "orden_aleatorio": corrida_id,
                        "bloque_replica": rep,
                        "vectorizacion": vec,
                        "cache_esquemas": cache,
                        "formato_io": fmt,
                        "tiempo_ms": t_ms,
                        "log_tiempo": float(np.log(t_ms)),
                        "tamano_bytes": tam_b,
                        "tasa_error_pct": err,
                    }
                )

    df_2k = pd.DataFrame(corridas_2k)
    df_2k.to_csv(dir_salida_gold / "experimento_2k_corridas.csv", index=False, lineterminator="\n")

    modelo_2k = ols(
        "tiempo_ms ~ C(bloque_replica) + C(vectorizacion) * C(cache_esquemas) * C(formato_io)", data=df_2k
    ).fit()
    anova_2k = anova_lm(modelo_2k, typ=2).reset_index().rename(columns={"index": "termino"})

    # Validación de supuestos sobre residuos (Puerta 3)
    resid_2k = modelo_2k.resid
    shapiro_stat, shapiro_p = stats.shapiro(resid_2k)
    grupos_trat = [g["tiempo_ms"].values for _, g in df_2k.groupby(["vectorizacion", "cache_esquemas", "formato_io"])]
    lev_stat, lev_p = stats.levene(*grupos_trat)
    dw_stat = float(durbin_watson(resid_2k))

    # También evaluamos modelo en log(tiempo) por si la escala temporal muestra heterocedasticidad
    modelo_2k_log = ols(
        "log_tiempo ~ C(bloque_replica) + C(vectorizacion) * C(cache_esquemas) * C(formato_io)", data=df_2k
    ).fit()
    _, shapiro_log_p = stats.shapiro(modelo_2k_log.resid)
    grupos_trat_log = [g["log_tiempo"].values for _, g in df_2k.groupby(["vectorizacion", "cache_esquemas", "formato_io"])]
    _, lev_log_p = stats.levene(*grupos_trat_log)

    # ==========================================================
    # 2. DISEÑO 2 FACTORES CON 3 NIVELES (3x3 ANOVA CON INTERACCIÓN)
    # ==========================================================
    escalas = {"1x": df_orig, "5x": df_5x, "10x": pd.concat([df_orig] * 10, ignore_index=True)}
    formatos_3 = ["CSV", "CSV_Gzip", "Parquet_Snappy"]
    combinaciones_3x3 = list(itertools.product(formatos_3, ["1x", "5x", "10x"]))

    corridas_3x3 = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        cid = 0
        for rep in range(1, 3):  # 2 réplicas por tratamiento = 18 corridas
            for idx in rng.permutation(len(combinaciones_3x3)):
                cid += 1
                fmt, esc = combinaciones_3x3[int(idx)]
                df_esc = escalas[esc]
                t0 = time.perf_counter()
                if fmt == "CSV":
                    p = tmp_dir / f"c3_{cid}.csv"
                    df_esc.to_csv(p, index=False, lineterminator="\n")
                    _ = pd.read_csv(p)
                elif fmt == "CSV_Gzip":
                    p = tmp_dir / f"c3_{cid}.csv.gz"
                    df_esc.to_csv(p, index=False, compression="gzip", lineterminator="\n")
                    _ = pd.read_csv(p, compression="gzip")
                else:
                    p = tmp_dir / f"c3_{cid}.parquet"
                    df_esc.to_parquet(p, index=False, compression="snappy")
                    _ = pd.read_parquet(p)
                t_ms = (time.perf_counter() - t0) * 1000.0
                corridas_3x3.append(
                    {
                        "orden": cid,
                        "replica": rep,
                        "formato_io": fmt,
                        "escala_datos": esc,
                        "tiempo_ms": round(t_ms, 3),
                        "tamano_bytes": int(p.stat().st_size),
                    }
                )

    df_3x3 = pd.DataFrame(corridas_3x3)
    df_3x3.to_csv(dir_salida_gold / "experimento_anova_3x3.csv", index=False, lineterminator="\n")
    mod_3x3 = ols("tiempo_ms ~ C(formato_io) * C(escala_datos)", data=df_3x3).fit()
    anova_3x3 = anova_lm(mod_3x3, typ=2).reset_index().rename(columns={"index": "termino"})
    anova_3x3.to_csv(dir_salida_gold / "experimento_anova_resumen.csv", index=False, lineterminator="\n")

    # ==========================================================
    # 3. DISEÑO COMPLETO 2^4 vs FRACCIONADO 2^{4-1} (D = ABC, RES IV)
    # ==========================================================
    matriz_2_4 = []
    for run_id, (a, b, c, d) in enumerate(itertools.product([-1, 1], repeat=4), start=1):
        es_fraccion = (d == a * b * c)
        matriz_2_4.append(
            {
                "corrida": run_id,
                "A_Vectorizacion": a,
                "B_Cache_LRU": b,
                "C_Parquet": c,
                "D_Snappy": d,
                "en_fraccionado_2_4_menos_1": es_fraccion,
            }
        )
    df_frac = pd.DataFrame(matriz_2_4)
    df_frac.to_csv(dir_salida_gold / "experimento_diseno_fraccionado.csv", index=False, lineterminator="\n")

    # ==========================================================
    # 4. CORRIDA DE CONFIRMACIÓN EN COMBINACIÓN ÓPTIMA
    # ==========================================================
    medias_2k = df_2k.groupby(["vectorizacion", "cache_esquemas", "formato_io"])["tiempo_ms"].mean().reset_index()
    opt_row = medias_2k.sort_values("tiempo_ms").iloc[0]
    opt_vec, opt_cache, opt_fmt = opt_row["vectorizacion"], opt_row["cache_esquemas"], opt_row["formato_io"]

    tiempos_conf = []
    with tempfile.TemporaryDirectory() as tmp:
        for r in range(1, 6):
            t_ms, _, _ = _ejecutar_corrida_2k(df_5x, grupos, opt_vec, opt_cache, opt_fmt, Path(tmp), r)
            tiempos_conf.append(t_ms)

    # Gráficas en docs/figuras/
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    medias_fmt_vec = df_2k.groupby(["vectorizacion", "formato_io"])["tiempo_ms"].mean().unstack()
    medias_fmt_vec.plot(kind="bar", ax=axes[0], color=["#94A3B8", "#0284C7"])
    axes[0].set_title("Efectos Principales e Interacción (Diseño 2³)")
    axes[0].set_ylabel("Tiempo medio de procesamiento (ms)")
    axes[0].tick_params(axis="x", rotation=0)

    medias_3x3 = df_3x3.groupby(["escala_datos", "formato_io"])["tiempo_ms"].mean().unstack().loc[["1x", "5x", "10x"]]
    medias_3x3.plot(marker="o", linewidth=2, ax=axes[1])
    axes[1].set_title("Interacción Formato I/O × Escala de Datos (ANOVA 3×3)")
    axes[1].set_ylabel("Tiempo medio (ms)")
    axes[1].set_xlabel("Escala del dataset")
    plt.tight_layout()
    fig.savefig(dir_figuras / "02_efectos_interaccion.png", dpi=300)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    stats.probplot(resid_2k.values, dist="norm", plot=axes[0])
    axes[0].set_title(f"Q-Q Residuos 2³ (Shapiro p={shapiro_p:.3f})")
    axes[1].scatter(modelo_2k.fittedvalues, resid_2k, color="#0284C7", alpha=0.8)
    axes[1].axhline(0, color="r", linestyle="--", linewidth=0.8)
    axes[1].set_title(f"Residuos vs Ajustados (Levene p={lev_p:.3f})")
    axes[1].set_xlabel("Valor ajustado (ms)")
    axes[2].plot(df_2k["orden_aleatorio"], resid_2k.values, marker="o", linestyle="-", color="#16A34A")
    axes[2].axhline(0, color="r", linestyle="--", linewidth=0.8)
    axes[2].set_title(f"Independencia vs Orden (DW={dw_stat:.2f})")
    axes[2].set_xlabel("Orden aleatorio de corrida")
    plt.tight_layout()
    fig.savefig(dir_figuras / "02_residuos_anova.png", dpi=300)
    plt.close(fig)

    resumen = {
        "n_corridas_2k": int(len(df_2k)),
        "n_corridas_3x3": int(len(df_3x3)),
        "ahorro_fraccionado_pct": 50.0,
        "combinacion_optima": {"vectorizacion": opt_vec, "cache": opt_cache, "formato": opt_fmt},
        "media_predicha_optima_ms": round(float(opt_row["tiempo_ms"]), 2),
        "confirmacion_media_ms": round(float(np.mean(tiempos_conf)), 2),
        "confirmacion_de_ms": round(float(np.std(tiempos_conf, ddof=1)), 2),
        "shapiro_resid_p": round(float(shapiro_p), 4),
        "levene_resid_p": round(float(lev_p), 4),
        "shapiro_log_p": round(float(shapiro_log_p), 4),
        "levene_log_p": round(float(lev_log_p), 4),
        "durbin_watson": round(dw_stat, 4),
        "anova_2k": json.loads(anova_2k.to_json(orient="records")),
        "anova_3x3": json.loads(anova_3x3.to_json(orient="records")),
    }
    (dir_salida_gold / "estadistica_experimento_resumen.json").write_text(
        json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
    )
    print(f"Experimento Factorial OK: Optimo={resumen['combinacion_optima']}, Confirm={resumen['confirmacion_media_ms']}ms")
    return resumen


if __name__ == "__main__":
    ejecutar_experimento_factorial()
