"""Módulo Estadístico E3: Estadística Multivariada (Normalidad Mardia/HZ, PCA y MANOVA).

Evalúa la matriz multivariada (>= 5 variables numéricas) de la Capa Oro, aplica la
Puerta de Calidad 3 (normalidad multivariada y distancias de Mahalanobis), ejecuta
Análisis de Componentes Principales (PCA) con biplot y compara grupos mediante MANOVA.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from statsmodels.multivariate.manova import MANOVA

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_PROYECTO / "src" / "bronze"))
from common import RAIZ  # noqa: E402

VARS_MULTIVARIADAS = [
    "total_cves",
    "cves_criticos",
    "cves_altos",
    "cvss_promedio",
    "cvss_max",
    "conteo_kev_catalogo",
]


def prueba_mardia_y_hz(X: np.ndarray) -> dict[str, float]:
    """Calcula pruebas de normalidad multivariada de Mardia (asimetría/curtosis) y Henze-Zirkler."""
    n, p = X.shape
    X_c = X - np.mean(X, axis=0)
    S = np.cov(X_c, rowvar=False, bias=True) + np.eye(p) * 1e-8
    S_inv = np.linalg.inv(S)

    # Matriz de productos cuadráticos D_ij = (x_i - mu)^T S^-1 (x_j - mu)
    G = X_c @ S_inv @ X_c.T
    d2 = np.diag(G)

    # Mardia asimetría y curtosis
    b1p = float(np.sum(G**3) / (n**2))
    b2p = float(np.sum(d2**2) / n)
    chi_asim = n * b1p / 6.0
    df_asim = p * (p + 1) * (p + 2) / 6.0
    p_mardia_asim = float(1.0 - stats.chi2.cdf(chi_asim, df=df_asim))

    esperado_kurt = p * (p + 2)
    var_kurt = 8.0 * p * (p + 2) / n
    z_kurt = (b2p - esperado_kurt) / np.sqrt(var_kurt)
    p_mardia_kurt = float(2.0 * (1.0 - stats.norm.cdf(abs(z_kurt))))

    # Henze-Zirkler (suavizamiento óptimo beta)
    beta = (1.0 / np.sqrt(2.0)) * (((2.0 * p + 1.0) / 4.0) ** (1.0 / (p + 4.0))) * (n ** (1.0 / (p + 4.0)))
    # Distancias cuadradas entre pares ||Y_i - Y_j||^2 = d2_i + d2_j - 2 G_ij
    dist_ij = np.maximum(d2[:, None] + d2[None, :] - 2.0 * G, 0.0)
    term1 = np.sum(np.exp(-(beta**2) / 2.0 * dist_ij)) / (n**2)
    term2 = (2.0 * ((1.0 + beta**2) ** (-p / 2.0)) / n) * np.sum(
        np.exp(-(beta**2) / (2.0 * (1.0 + beta**2)) * d2)
    )
    term3 = (1.0 + 2.0 * beta**2) ** (-p / 2.0)
    hz = float(n * (term1 - term2 + term3))

    # Aproximación log-normal estándar de Henze-Zirkler (1990)
    a = 1.0 + 2.0 * beta**2
    w_b = (1.0 + beta**2) * (1.0 + 3.0 * beta**2)
    mu_hz = 1.0 - (a ** (-p / 2.0)) * (
        1.0 + (p * beta**2) / a + (p * (p + 2) * beta**4) / (2.0 * a**2)
    )
    si2_hz = 2.0 * ((1.0 + 4.0 * beta**2) ** (-p / 2.0)) + 2.0 * (a ** (-p)) * (
        1.0 + (2.0 * p * beta**4) / (a**2) + (3.0 * p * (p + 2) * beta**8) / (4.0 * a**4)
    ) - 4.0 * (w_b ** (-p / 2.0)) * (
        1.0 + (3.0 * p * beta**4) / (2.0 * w_b) + (p * (p + 2) * beta**8) / (2.0 * w_b**2)
    )
    si2_hz = max(float(si2_hz), 1e-12)
    mu_hz = max(float(mu_hz), 1e-12)
    ln_mu = np.log(np.sqrt((mu_hz**4) / (si2_hz + mu_hz**2)))
    ln_sd = np.sqrt(np.log((si2_hz + mu_hz**2) / (mu_hz**2)))
    p_hz = float(1.0 - stats.lognorm.cdf(hz, s=ln_sd, scale=np.exp(ln_mu)))

    return {
        "mardia_asimetria_b1p": round(b1p, 4),
        "mardia_asimetria_p": round(p_mardia_asim, 6),
        "mardia_curtosis_b2p": round(b2p, 4),
        "mardia_curtosis_p": round(p_mardia_kurt, 6),
        "henze_zirkler_hz": round(hz, 4),
        "henze_zirkler_p": round(p_hz, 6),
        "mahalanobis_d2": d2,
    }


def ejecutar_analisis_multivariado(
    ruta_gold: Path | None = None,
    dir_salida_gold: Path | None = None,
    dir_figuras: Path | None = None,
) -> dict:
    """Ejecuta el laboratorio multivariado completo y guarda tablas y figuras."""
    ruta_gold = ruta_gold or (RAIZ / "data" / "gold" / "series_mensuales.csv")
    dir_salida_gold = dir_salida_gold or (RAIZ / "data" / "gold")
    dir_figuras = dir_figuras or (RAIZ / "docs" / "figuras")
    dir_salida_gold.mkdir(parents=True, exist_ok=True)
    dir_figuras.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(ruta_gold)
    X_df = df[VARS_MULTIVARIADAS].astype(float)

    # 1. Matrices de Covarianza y Correlación
    cov_mat = X_df.cov()
    corr_mat = X_df.corr()
    cov_mat.to_csv(dir_salida_gold / "estadistica_covarianza.csv", lineterminator="\n")
    corr_mat.to_csv(dir_salida_gold / "estadistica_correlacion.csv", lineterminator="\n")

    fig, ax = plt.subplots(figsize=(7, 5.5))
    sns.heatmap(corr_mat, annot=True, fmt=".2f", cmap="RdBu_r", center=0, vmin=-1, vmax=1, ax=ax)
    ax.set_title("Matriz de Correlaciones Multivariada (6 Indicadores de Exposición)")
    plt.tight_layout()
    fig.savefig(dir_figuras / "03_matriz_correlacion.png", dpi=300)
    plt.close(fig)

    # 2. Normalidad Multivariada y Distancias de Mahalanobis (Puerta 3)
    res_norm = prueba_mardia_y_hz(X_df.values)
    d2_sorted = np.sort(res_norm.pop("mahalanobis_d2"))
    n_obs, p_vars = X_df.shape
    cuantiles_teoricos = stats.chi2.ppf((np.arange(1, n_obs + 1) - 0.5) / n_obs, df=p_vars)

    fig, ax = plt.subplots(figsize=(6.5, 5))
    ax.scatter(cuantiles_teoricos, d2_sorted, color="#0284C7", alpha=0.75, s=22, label="Observaciones")
    lim_max = max(float(cuantiles_teoricos.max()), float(d2_sorted.max())) * 0.6
    ax.plot([0, lim_max], [0, lim_max], "r--", linewidth=1.3, label="Referencia Chi-cuadrado")
    ax.set_xlabel(f"Cuantiles Teóricos $\\chi^2_{{{p_vars}}}$")
    ax.set_ylabel("Distancia de Mahalanobis al Cuadrado ($D^2$)")
    ax.set_title(f"Q-Q Multivariado (HZ={res_norm['henze_zirkler_hz']}, p={res_norm['henze_zirkler_p']:.4f})")
    ax.legend()
    plt.tight_layout()
    fig.savefig(dir_figuras / "03_mahalanobis_qq.png", dpi=300)
    plt.close(fig)

    # 3. PCA Estandarizado
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_df.values)
    pca = PCA(n_components=len(VARS_MULTIVARIADAS))
    scores = pca.fit_transform(X_scaled)
    var_exp = pca.explained_variance_ratio_
    var_cum = np.cumsum(var_exp)

    # Tabla de cargas interpretadas con nombres de negocio
    cargas_df = pd.DataFrame(
        pca.components_.T,
        index=VARS_MULTIVARIADAS,
        columns=[f"PC{i+1}" for i in range(len(VARS_MULTIVARIADAS))],
    )
    cargas_df.index.name = "variable"
    cargas_df.to_csv(dir_salida_gold / "estadistica_pca_cargas.csv", lineterminator="\n")

    proy_df = pd.DataFrame(
        {
            "grupo": df["grupo"],
            "macro_categoria": df["macro_categoria"],
            "periodo": df["periodo"],
            "nivel_riesgo_mensual": df["nivel_riesgo_mensual"],
            "PC1_Indice_Volumen_Severidad": np.round(scores[:, 0], 4),
            "PC2_Indice_Explotacion_Activa": np.round(scores[:, 1], 4),
            "PC3_Criticidad_Extrema": np.round(scores[:, 2], 4),
        }
    )
    proy_df.to_csv(dir_salida_gold / "estadistica_pca_proyeccion.csv", index=False, lineterminator="\n")

    # Gráfica 3: Sedimentación + Biplot PC1 vs PC2
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2))
    comps = np.arange(1, len(var_exp) + 1)
    axes[0].bar(comps, var_exp * 100, color="#0284C7", alpha=0.8, label="Varianza individual")
    axes[0].plot(comps, var_cum * 100, color="#DC2626", marker="o", linewidth=2, label="Varianza acumulada")
    axes[0].axhline(80, color="gray", linestyle="--", linewidth=0.9, label="Umbral 80 %")
    axes[0].set_xlabel("Componente Principal")
    axes[0].set_ylabel("Varianza Explicada (%)")
    axes[0].set_title("Gráfica de Sedimentación (Scree Plot)")
    axes[0].legend(loc="center right", fontsize=8.5)

    paleta = {
        "windows_office": "#DC2626",
        "camaras_ip": "#D97706",
        "modems_red": "#0284C7",
        "soporte_remoto": "#7C3AED",
        "impresoras_hp": "#16A34A",
        "contpaqi": "#475569",
    }
    for grp, color in paleta.items():
        sub = proy_df[proy_df["grupo"] == grp]
        axes[1].scatter(
            sub["PC1_Indice_Volumen_Severidad"],
            sub["PC2_Indice_Explotacion_Activa"],
            color=color,
            alpha=0.65,
            s=30,
            label=grp,
        )
    # Vectores de carga escalados para el biplot
    escala_vec = 3.5
    for idx_v, var_name in enumerate(VARS_MULTIVARIADAS):
        vx = float(pca.components_[0, idx_v]) * escala_vec
        vy = float(pca.components_[1, idx_v]) * escala_vec
        axes[1].arrow(0, 0, vx, vy, color="#0F172A", alpha=0.85, head_width=0.12, length_includes_head=True)
        axes[1].text(vx * 1.12, vy * 1.12, var_name, fontsize=7.5, fontweight="bold", color="#0F172A")
    axes[1].axhline(0, color="#CBD5E1", linewidth=0.8)
    axes[1].axvline(0, color="#CBD5E1", linewidth=0.8)
    axes[1].set_xlabel(f"PC1: Índice Volumen y Severidad ({var_exp[0]*100:.1f} %)")
    axes[1].set_ylabel(f"PC2: Índice Explotación Activa ({var_exp[1]*100:.1f} %)")
    axes[1].set_title("Biplot Multivariado (Perfiles de Exposición PYME)")
    axes[1].legend(loc="upper left", fontsize=7.5)
    plt.tight_layout()
    fig.savefig(dir_figuras / "03_pca_sedimentacion_biplot.png", dpi=300)
    plt.close(fig)

    # 4. MANOVA por macro_categoria (3 grupos balanceados: 122 obs c/u) y por grupo (6 grupos)
    formula_macro = " + ".join(VARS_MULTIVARIADAS) + " ~ C(macro_categoria)"
    mv_macro = MANOVA.from_formula(formula_macro, data=df).mv_test()
    stats_macro = mv_macro.results["C(macro_categoria)"]["stat"]

    formula_grupo = " + ".join(VARS_MULTIVARIADAS) + " ~ C(grupo)"
    mv_grupo = MANOVA.from_formula(formula_grupo, data=df).mv_test()
    stats_grupo = mv_grupo.results["C(grupo)"]["stat"]

    filas_manova = []
    for factor, tabla in [("macro_categoria (3 grupos)", stats_macro), ("grupo (6 familias)", stats_grupo)]:
        for prueba_nombre, row in tabla.iterrows():
            filas_manova.append(
                {
                    "factor_agrupacion": factor,
                    "estadistico": str(prueba_nombre),
                    "valor": round(float(row["Value"]), 5),
                    "F_valor": round(float(row["F Value"]), 4),
                    "num_df": float(row["Num DF"]),
                    "den_df": float(row["Den DF"]),
                    "p_valor": float(row["Pr > F"]),
                }
            )
    df_manova = pd.DataFrame(filas_manova)
    df_manova.to_csv(dir_salida_gold / "estadistica_manova.csv", index=False, lineterminator="\n")

    resumen = {
        "variables": VARS_MULTIVARIADAS,
        "n_observaciones": int(n_obs),
        "normalidad_multivariada": res_norm,
        "puerta3_normalidad_cumplida": bool(res_norm["henze_zirkler_p"] > 0.05),
        "metodo_robusto_aplicado": "Traza de Pillai (robusta ante no normalidad multivariada en diseño balanceado)",
        "pca_varianza_explicada_pct": [round(float(v * 100), 2) for v in var_exp],
        "pca_varianza_acumulada_pc1_pc2_pct": round(float(var_cum[1] * 100), 2),
        "manova_pillai_macro_p": float(stats_macro.loc["Pillai's trace", "Pr > F"]),
        "manova_wilks_macro_p": float(stats_macro.loc["Wilks' lambda", "Pr > F"]),
        "manova_pillai_grupo_p": float(stats_grupo.loc["Pillai's trace", "Pr > F"]),
    }
    (dir_salida_gold / "estadistica_multivariado_resumen.json").write_text(
        json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
    )
    print(
        f"Multivariado OK: Var PC1+PC2={resumen['pca_varianza_acumulada_pc1_pc2_pct']}%, "
        f"Pillai p={resumen['manova_pillai_macro_p']:.2e}"
    )
    return resumen


if __name__ == "__main__":
    ejecutar_analisis_multivariado()
