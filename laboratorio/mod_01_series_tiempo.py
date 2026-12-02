"""Módulo Estadístico E1: Series de Tiempo y Pronóstico (SES, Holt, Holt-Winters, ARIMA).

Implementa la evaluación estadística rigurosa de la serie mensual agregada del
Observatorio PYME (`data/gold/series_mensuales.csv`), validando supuestos
(Puerta de Calidad 3) antes de publicar los pronósticos al tablero.
"""
from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.holtwinters import ExponentialSmoothing, Holt, SimpleExpSmoothing
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.stattools import adfuller, ccf

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "bronze"))
from common import RAIZ  # noqa: E402


def _metricas_error(y_real: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    y_real = np.asarray(y_real, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    mae = float(np.mean(np.abs(y_real - y_pred)))
    rmse = float(np.sqrt(np.mean((y_real - y_pred) ** 2)))
    mask = y_real != 0
    mape = float(np.mean(np.abs((y_real[mask] - y_pred[mask]) / y_real[mask])) * 100.0) if mask.any() else 0.0
    return {"MAE": round(mae, 3), "RMSE": round(rmse, 3), "MAPE_pct": round(mape, 2)}


def ejecutar_analisis_series_tiempo(
    ruta_gold: Path | None = None,
    dir_salida_gold: Path | None = None,
    dir_figuras: Path | None = None,
    horizontes_prueba: int = 12,
    horizontes_futuro: int = 6,
) -> dict:
    """Ejecuta el laboratorio completo de series de tiempo y guarda tablas y figuras."""
    ruta_gold = ruta_gold or (RAIZ / "data" / "gold" / "series_mensuales.csv")
    dir_salida_gold = dir_salida_gold or (RAIZ / "data" / "gold")
    dir_figuras = dir_figuras or (RAIZ / "docs" / "figuras")
    dir_salida_gold.mkdir(parents=True, exist_ok=True)
    dir_figuras.mkdir(parents=True, exist_ok=True)

    df_raw = pd.read_csv(ruta_gold)
    serie_df = (
        df_raw.groupby("periodo", as_index=False)
        .agg(
            total_cves=("total_cves", "sum"),
            cves_criticos=("cves_criticos", "sum"),
            cvss_promedio=("cvss_promedio", "mean"),
        )
        .sort_values("periodo")
        .reset_index(drop=True)
    )
    serie_df["fecha"] = pd.to_datetime(serie_df["periodo"] + "-01")
    ts = pd.Series(serie_df["total_cves"].values, index=pd.DatetimeIndex(serie_df["fecha"], freq="MS"), dtype=float)
    ts_crit = pd.Series(serie_df["cves_criticos"].values, index=ts.index, dtype=float)

    # 1. Descomposición Aditiva vs Multiplicativa
    ts_pos = ts.clip(lower=1.0)
    desc_add = seasonal_decompose(ts, model="additive", period=12)
    desc_mul = seasonal_decompose(ts_pos, model="multiplicative", period=12)
    std_resid_add = float(desc_add.resid.dropna().std())
    # Para multiplicativo comparamos error de reconstrucción respecto a serie original
    recon_mul = (desc_mul.trend * desc_mul.seasonal * desc_mul.resid).dropna()
    err_mul = float((ts_pos.loc[recon_mul.index] - (desc_mul.trend * desc_mul.seasonal).loc[recon_mul.index]).std())
    err_add = float((ts.loc[desc_add.resid.dropna().index] - (desc_add.trend + desc_add.seasonal).loc[desc_add.resid.dropna().index]).std())
    modelo_desc = "aditivo" if err_add <= err_mul else "multiplicativo"

    fig, axes = plt.subplots(4, 1, figsize=(10, 8), sharex=True)
    desc_add.observed.plot(ax=axes[0], color="#0F172A", title="Observada: Total CVEs Mensuales del Observatorio")
    desc_add.trend.plot(ax=axes[1], color="#0284C7", title="Tendencia (Media Móvil 12m)")
    desc_add.seasonal.plot(ax=axes[2], color="#16A34A", title=f"Estacionalidad ({modelo_desc.title()})")
    desc_add.resid.plot(ax=axes[3], color="#DC2626", title=f"Residuos (DE={std_resid_add:.2f})")
    plt.tight_layout()
    fig.savefig(dir_figuras / "01_descomposicion_serie.png", dpi=300)
    plt.close(fig)

    # 2. Estacionariedad (ADF)
    adf_orig = adfuller(ts, autolag="AIC")
    ts_diff1 = ts.diff().dropna()
    adf_diff1 = adfuller(ts_diff1, autolag="AIC")
    d_rec = 0 if adf_orig[1] < 0.05 else 1

    # 3. ACF, PACF y Correlación Cruzada (CCF)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    plot_acf(ts_diff1, lags=18, ax=axes[0], title="ACF (1ra Diferencia)")
    plot_pacf(ts_diff1, lags=18, ax=axes[1], method="ywm", title="PACF (1ra Diferencia)")
    # Correlación cruzada manual centrada en rezagos -6..+6
    lags_ccf = list(range(-6, 7))
    x_norm = (ts - ts.mean()) / (ts.std() + 1e-9)
    y_norm = (ts_crit - ts_crit.mean()) / (ts_crit.std() + 1e-9)
    ccf_pos = ccf(x_norm, y_norm, adjusted=False)[:7]
    ccf_neg = ccf(y_norm, x_norm, adjusted=False)[1:7][::-1]
    ccf_vals = np.concatenate([ccf_neg, ccf_pos])
    axes[2].stem(lags_ccf, ccf_vals)
    axes[2].axhline(1.96 / np.sqrt(len(ts)), color="r", linestyle="--", linewidth=0.8)
    axes[2].axhline(-1.96 / np.sqrt(len(ts)), color="r", linestyle="--", linewidth=0.8)
    axes[2].set_title("Correlación Cruzada: Total CVEs vs Críticos")
    axes[2].set_xlabel("Rezago (meses)")
    plt.tight_layout()
    fig.savefig(dir_figuras / "01_acf_pacf_ccf.png", dpi=300)
    plt.close(fig)

    # 4. Separación Train / Test (últimos 12 periodos)
    train = ts.iloc[:-horizontes_prueba]
    test = ts.iloc[-horizontes_prueba:]

    resultados_modelos = []
    predicciones_test = {}

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        # Modelo 1: SES
        fit_ses = SimpleExpSmoothing(train, initialization_method="estimated").fit()
        pred_ses = fit_ses.forecast(len(test))
        m_ses = _metricas_error(test.values, pred_ses.values)
        resultados_modelos.append({"modelo": "SES", "aic": round(float(fit_ses.aic), 2), **m_ses})
        predicciones_test["SES"] = pred_ses

        # Modelo 2: Holt
        fit_holt = Holt(train, initialization_method="estimated").fit()
        pred_holt = fit_holt.forecast(len(test))
        m_holt = _metricas_error(test.values, pred_holt.values)
        resultados_modelos.append({"modelo": "Holt", "aic": round(float(fit_holt.aic), 2), **m_holt})
        predicciones_test["Holt"] = pred_holt

        # Modelo 3: Holt-Winters Aditivo
        fit_hw = ExponentialSmoothing(
            train, trend="add", seasonal="add", seasonal_periods=12, initialization_method="estimated"
        ).fit()
        pred_hw = fit_hw.forecast(len(test))
        m_hw = _metricas_error(test.values, pred_hw.values)
        resultados_modelos.append({"modelo": "Holt_Winters", "aic": round(float(fit_hw.aic), 2), **m_hw})
        predicciones_test["Holt_Winters"] = pred_hw

        # Modelo 4: ARIMA / SARIMA (búsqueda de orden p,d,q guiada por AIC)
        mejor_aic = float("inf")
        mejor_orden = (1, d_rec, 1)
        mejor_fit_arima = None
        for p in [0, 1, 2]:
            for q in [0, 1, 2]:
                try:
                    mod = SARIMAX(
                        train,
                        order=(p, d_rec, q),
                        enforce_stationarity=False,
                        enforce_invertibility=False,
                    )
                    res = mod.fit(disp=False)
                    if res.aic < mejor_aic:
                        mejor_aic = float(res.aic)
                        mejor_orden = (p, d_rec, q)
                        mejor_fit_arima = res
                except Exception:
                    continue

        pred_arima = mejor_fit_arima.forecast(len(test))
        m_arima = _metricas_error(test.values, pred_arima.values)
        nombre_arima = f"ARIMA{mejor_orden}"
        resultados_modelos.append({"modelo": nombre_arima, "aic": round(mejor_aic, 2), **m_arima})
        predicciones_test[nombre_arima] = pred_arima

    df_modelos = pd.DataFrame(resultados_modelos).sort_values("RMSE").reset_index(drop=True)
    df_modelos["es_ganador"] = False
    df_modelos.loc[0, "es_ganador"] = True
    ganador = str(df_modelos.loc[0, "modelo"])
    df_modelos.to_csv(dir_salida_gold / "estadistica_pronostico_modelos.csv", index=False, lineterminator="\n")

    # 5. Validación de Residuos del Modelo Ganador (Puerta 3) y Pronóstico Futuro
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if ganador == "SES":
            modelo_full = SimpleExpSmoothing(ts, initialization_method="estimated").fit()
            fc_mean = modelo_full.forecast(horizontes_futuro)
            resid_full = pd.Series(modelo_full.resid, index=ts.index).dropna()
            std_r = float(resid_full.std())
            h_steps = np.arange(1, horizontes_futuro + 1)
            fc_low = fc_mean - 1.96 * std_r * np.sqrt(h_steps)
            fc_high = fc_mean + 1.96 * std_r * np.sqrt(h_steps)
        elif ganador == "Holt":
            modelo_full = Holt(ts, initialization_method="estimated").fit()
            fc_mean = modelo_full.forecast(horizontes_futuro)
            resid_full = pd.Series(modelo_full.resid, index=ts.index).dropna()
            std_r = float(resid_full.std())
            h_steps = np.arange(1, horizontes_futuro + 1)
            fc_low = fc_mean - 1.96 * std_r * np.sqrt(h_steps)
            fc_high = fc_mean + 1.96 * std_r * np.sqrt(h_steps)
        elif ganador == "Holt_Winters":
            modelo_full = ExponentialSmoothing(
                ts, trend="add", seasonal="add", seasonal_periods=12, initialization_method="estimated"
            ).fit()
            fc_mean = modelo_full.forecast(horizontes_futuro)
            resid_full = pd.Series(modelo_full.resid, index=ts.index).dropna()
            std_r = float(resid_full.std())
            h_steps = np.arange(1, horizontes_futuro + 1)
            fc_low = fc_mean - 1.96 * std_r * np.sqrt(h_steps)
            fc_high = fc_mean + 1.96 * std_r * np.sqrt(h_steps)
        else:
            modelo_full = SARIMAX(
                ts, order=mejor_orden, enforce_stationarity=False, enforce_invertibility=False
            ).fit(disp=False)
            fc_obj = modelo_full.get_forecast(steps=horizontes_futuro)
            fc_mean = fc_obj.predicted_mean
            conf_int = fc_obj.conf_int(alpha=0.05)
            fc_low = conf_int.iloc[:, 0]
            fc_high = conf_int.iloc[:, 1]
            resid_full = pd.Series(modelo_full.resid, index=ts.index).dropna()

    # Ljung-Box y estabilidad de varianza (Levene entre primera y segunda mitad de residuos)
    lb_df = acorr_ljungbox(resid_full, lags=[6, 12], return_df=True)
    lb_p6 = float(lb_df.loc[6, "lb_pvalue"])
    lb_p12 = float(lb_df.loc[12, "lb_pvalue"])
    mitad = len(resid_full) // 2
    _, lev_p = stats.levene(resid_full.iloc[:mitad], resid_full.iloc[mitad:])

    # Guardar pronóstico futuro para el tablero
    df_futuro = pd.DataFrame(
        {
            "periodo": fc_mean.index.strftime("%Y-%m"),
            "modelo_ganador": ganador,
            "pronostico_cves": np.round(np.clip(fc_mean.values, 0, None), 2),
            "ic95_inferior": np.round(np.clip(fc_low.values, 0, None), 2),
            "ic95_superior": np.round(np.clip(fc_high.values, 0, None), 2),
        }
    )
    df_futuro.to_csv(dir_salida_gold / "estadistica_pronostico_futuro.csv", index=False, lineterminator="\n")

    # Gráfica 3: Comparativa Hold-out + Pronóstico 6 meses
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(train.index, train.values, label="Entrenamiento", color="#334155", linewidth=1.8)
    ax.plot(test.index, test.values, label="Prueba Real (12m)", color="#0F172A", linewidth=2.2, marker="o", markersize=4)
    colores = {"SES": "#94A3B8", "Holt": "#F59E0B", "Holt_Winters": "#10B981", nombre_arima: "#2563EB"}
    for nom, pred in predicciones_test.items():
        estilo = "-" if nom == ganador else "--"
        ax.plot(test.index, pred.values, linestyle=estilo, linewidth=2.0 if nom == ganador else 1.2, color=colores[nom], label=f"{nom}")
    ax.plot(fc_mean.index, np.clip(fc_mean.values, 0, None), color="#DC2626", linewidth=2.2, marker="s", markersize=4, label=f"Pronóstico 6m ({ganador})")
    ax.fill_between(fc_mean.index, np.clip(fc_low.values, 0, None), np.clip(fc_high.values, 0, None), color="#FCA5A5", alpha=0.35, label="IC 95 %")
    ax.set_title("Evaluación Out-of-Sample y Pronóstico de Exposición Mensual PYME")
    ax.set_ylabel("CVEs mensuales")
    ax.legend(loc="upper left", ncol=2, fontsize=8.5)
    plt.tight_layout()
    fig.savefig(dir_figuras / "01_comparativa_pronostico.png", dpi=300)
    plt.close(fig)

    # Gráfica 4: Diagnóstico de residuos del modelo ganador
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    axes[0].plot(resid_full.index, resid_full.values, color="#0284C7")
    axes[0].axhline(0, color="k", linestyle="--", linewidth=0.8)
    axes[0].set_title(f"Residuos {ganador} (Levene p={lev_p:.3f})")
    plot_acf(resid_full, lags=15, ax=axes[1], title=f"ACF Residuos (Ljung-Box p12={lb_p12:.3f})")
    stats.probplot(resid_full.values, dist="norm", plot=axes[2])
    axes[2].set_title("Q-Q Plot de Residuos")
    plt.tight_layout()
    fig.savefig(dir_figuras / "01_residuos_diagnostico.png", dpi=300)
    plt.close(fig)

    resumen = {
        "n_meses": int(len(ts)),
        "periodo_inicio": str(serie_df["periodo"].iloc[0]),
        "periodo_fin": str(serie_df["periodo"].iloc[-1]),
        "descomposicion_elegida": modelo_desc,
        "err_resid_aditivo": round(err_add, 3),
        "err_resid_multiplicativo": round(err_mul, 3),
        "adf_original_stat": round(float(adf_orig[0]), 4),
        "adf_original_pvalue": round(float(adf_orig[1]), 4),
        "adf_diff1_stat": round(float(adf_diff1[0]), 4),
        "adf_diff1_pvalue": round(float(adf_diff1[1]), 4),
        "d_recomendado": d_rec,
        "ccf_lag0": round(float(ccf_vals[6]), 4),
        "modelo_ganador": ganador,
        "ljung_box_p_lag6": round(lb_p6, 4),
        "ljung_box_p_lag12": round(lb_p12, 4),
        "varianza_levene_p": round(float(lev_p), 4),
        "puerta3_ruido_blanco": bool(lb_p12 > 0.05),
        "tabla_modelos": resultados_modelos,
    }
    (dir_salida_gold / "estadistica_series_resumen.json").write_text(
        json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
    )
    print(f"Series de Tiempo OK: Ganador={ganador}, ADF p={resumen['adf_original_pvalue']}, Ljung-Box p12={resumen['ljung_box_p_lag12']}")
    return resumen


if __name__ == "__main__":
    ejecutar_analisis_series_tiempo()
