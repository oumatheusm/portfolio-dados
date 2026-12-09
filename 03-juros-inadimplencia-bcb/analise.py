"""Juros x inadimplência do cartão de crédito no Brasil (dados do Banco Central).

Pergunta: quando a Selic sobe, a inadimplência do cartão de crédito sobe junto? Com quantos meses de atraso?
Saídas: resultados/*.csv, graficos/*.png e dashboard.html (interativo).
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).parent
DATA, OUT, GRAF = RAIZ / "data", RAIZ / "resultados", RAIZ / "graficos"
OUT.mkdir(exist_ok=True); GRAF.mkdir(exist_ok=True)


def carregar(arquivo, nome):
    d = pd.read_csv(DATA / arquivo)
    d["data"] = pd.to_datetime(d["data"], format="%d/%m/%Y")
    return d.set_index("data")["valor"].rename(nome)


# 1. Carregar e juntar as séries por mês
df = pd.concat([
    carregar("sgs_21129_cartao_pf.csv", "inad_cartao"),
    carregar("sgs_21084_inad_pf_total.csv", "inad_pf_total"),
    carregar("sgs_4189_selic_aa.csv", "selic"),
    carregar("sgs_433_ipca_mes.csv", "ipca_mes"),
], axis=1).dropna()

# 2. Novas colunas: IPCA acumulado em 12 meses e juro real
df["ipca_12m"] = ((1 + df["ipca_mes"] / 100).rolling(12).apply(np.prod, raw=True) - 1) * 100
df["juro_real"] = ((1 + df["selic"] / 100) / (1 + df["ipca_12m"] / 100) - 1) * 100
df.round(3).to_csv(OUT / "base_mensal.csv")

# 3. Correlação com defasagem: Selic de L meses atrás x inadimplência de hoje
defas = []
for L in range(0, 25):
    defas.append({
        "defasagem_meses": L,
        "corr_nivel_cartao": df["inad_cartao"].corr(df["selic"].shift(L)),
        "corr_var12m_cartao": df["inad_cartao"].diff(12).corr(df["selic"].diff(12).shift(L)),
        "corr_nivel_pf_total": df["inad_pf_total"].corr(df["selic"].shift(L)),
    })
defas = pd.DataFrame(defas).round(3)
defas.to_csv(OUT / "correlacao_por_defasagem.csv", index=False)
melhor = defas.loc[defas["corr_var12m_cartao"].idxmax()]

# 4. Resumo
ult = df.index.max()
resumo = {
    "periodo": f"{df.index.min():%m/%Y} a {ult:%m/%Y}",
    "meses": len(df),
    "inad_cartao_atual": df.loc[ult, "inad_cartao"],
    "inad_cartao_max": df["inad_cartao"].max(),
    "inad_cartao_max_mes": f"{df['inad_cartao'].idxmax():%m/%Y}",
    "inad_cartao_min": df["inad_cartao"].min(),
    "inad_cartao_min_mes": f"{df['inad_cartao'].idxmin():%m/%Y}",
    "razao_media_cartao_vs_pf": round((df["inad_cartao"] / df["inad_pf_total"]).mean(), 2),
    "selic_atual": df.loc[ult, "selic"],
    "melhor_defasagem_meses": int(melhor["defasagem_meses"]),
    "corr_var12m_melhor_defasagem": melhor["corr_var12m_cartao"],
    "corr_var12m_sem_defasagem": defas.loc[0, "corr_var12m_cartao"],
}
(OUT / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2, default=float))
print(json.dumps(resumo, ensure_ascii=False, indent=2, default=float))

# 5. Gráficos estáticos
AZUL, VERMELHO, CINZA = "#2563eb", "#dc2626", "#9ca3af"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False})

fig, ax1 = plt.subplots(figsize=(10, 4.5))
ax1.plot(df.index, df["inad_cartao"], color=VERMELHO, lw=2, label="Inadimplência cartão PF (%)")
ax1.plot(df.index, df["inad_pf_total"], color=VERMELHO, lw=1, ls="--", alpha=.6, label="Inadimplência PF total (%)")
ax1.set_ylabel("Inadimplência (% da carteira, atraso > 90 dias)")
ax2 = ax1.twinx()
ax2.plot(df.index, df["selic"], color=AZUL, lw=2, label="Selic (% a.a.)")
ax2.set_ylabel("Selic (% a.a.)")
linhas = ax1.get_legend_handles_labels()[0] + ax2.get_legend_handles_labels()[0]
ax1.legend(linhas, [l.get_label() for l in linhas], loc="upper left", fontsize=9)
ax1.set_title("Selic x inadimplência de pessoas físicas, 2011–2026")
fig.tight_layout(); fig.savefig(GRAF / "01_selic_vs_inadimplencia.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4))
cores = [AZUL if L != melhor["defasagem_meses"] else VERMELHO for L in defas["defasagem_meses"]]
ax.bar(defas["defasagem_meses"], defas["corr_var12m_cartao"], color=cores)
ax.axhline(0, color="black", lw=.8)
ax.set_xlabel("Defasagem da Selic (meses)"); ax.set_ylabel("Correlação")
ax.set_title("Variação em 12 meses: Selic de L meses atrás x inadimplência do cartão")
fig.tight_layout(); fig.savefig(GRAF / "02_correlacao_por_defasagem.png", dpi=150); plt.close(fig)

L = int(melhor["defasagem_meses"])
x = df["selic"].diff(12).shift(L); y = df["inad_cartao"].diff(12)
ok = x.notna() & y.notna()
fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.scatter(x[ok], y[ok], s=14, color=AZUL, alpha=.7)
coef = np.polyfit(x[ok], y[ok], 1)
xs = np.linspace(x[ok].min(), x[ok].max(), 50)
ax.plot(xs, np.polyval(coef, xs), color=VERMELHO)
ax.axhline(0, color=CINZA, lw=.8); ax.axvline(0, color=CINZA, lw=.8)
ax.set_xlabel(f"Variação da Selic em 12 meses, {L} meses antes (p.p.)")
ax.set_ylabel("Variação da inadimplência do cartão em 12 meses (p.p.)")
ax.set_title(f"Cada +1 p.p. na Selic ≈ {coef[0]:+.2f} p.p. na inadimplência {L} meses depois", fontsize=10)
fig.tight_layout(); fig.savefig(GRAF / "03_dispersao_defasada.png", dpi=150); plt.close(fig)
resumo["inclinacao_pp_por_pp"] = round(float(coef[0]), 3)
(OUT / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2, default=float))
print("inclinação:", round(coef[0], 3))

# 6. Dashboard interativo (HTML com Plotly)
serie = df.reset_index()
serie["data"] = serie["data"].dt.strftime("%Y-%m")
payload = {
    "data": serie["data"].tolist(),
    "cartao": serie["inad_cartao"].round(2).tolist(),
    "pf": serie["inad_pf_total"].round(2).tolist(),
    "selic": serie["selic"].round(2).tolist(),
    "ipca12": serie["ipca_12m"].round(2).fillna(-999).tolist(),
    "lags": defas["defasagem_meses"].tolist(),
    "corr": defas["corr_var12m_cartao"].tolist(),
    "resumo": {k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in resumo.items()},
}
tpl = (RAIZ / "dashboard_template.html").read_text()
(RAIZ / "dashboard.html").write_text(tpl.replace("__DADOS__", json.dumps(payload, ensure_ascii=False)))
print("dashboard.html gerado")
