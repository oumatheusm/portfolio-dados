"""Roda todas as consultas SQL (DuckDB), salva os resultados em CSV e gera os gráficos."""
from pathlib import Path
import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).parent
SQL = RAIZ / "sql"
OUT = RAIZ / "resultados"
GRAF = RAIZ / "graficos"
OUT.mkdir(exist_ok=True)
GRAF.mkdir(exist_ok=True)

con = duckdb.connect()
import os
os.chdir(RAIZ)
con.execute((SQL / "00_criar_tabelas.sql").read_text())

res = {}
for arq in sorted(SQL.glob("0[1-9]_*.sql")):
    df = con.execute(arq.read_text()).df()
    df.to_csv(OUT / f"{arq.stem}.csv", index=False)
    res[arq.stem] = df
    print(f"\n=== {arq.stem} ===\n{df.to_string(index=False)}")

AZUL, CINZA, VERMELHO = "#2563eb", "#9ca3af", "#dc2626"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

# 1. Receita mensal
k = res["01_kpis_mensais"]
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(k["mes"].astype(str).str[:7], k["receita"] / 1e6, color=AZUL)
ax.set_title("Receita mensal (R$ milhões) – pedidos entregues")
ax.tick_params(axis="x", rotation=60)
fig.tight_layout(); fig.savefig(GRAF / "01_receita_mensal.png", dpi=150); plt.close(fig)

# 2. Atraso x nota
a = res["04_atraso_vs_avaliacao"]
fig, ax = plt.subplots(figsize=(8, 4))
cores = [AZUL] + [VERMELHO] * (len(a) - 1)
ax.bar(a["situacao_entrega"].str[3:], a["nota_media"], color=cores)
for i, v in enumerate(a["nota_media"]):
    ax.text(i, v + 0.05, f"{v:.2f}", ha="center")
ax.set_ylim(0, 5); ax.set_title("Nota média da avaliação por situação da entrega")
fig.tight_layout(); fig.savefig(GRAF / "02_atraso_vs_nota.png", dpi=150); plt.close(fig)

# 3. RFM
r = res["07_segmentacao_rfm"]
fig, ax = plt.subplots(figsize=(8, 4))
y = range(len(r))
ax.barh([i + 0.2 for i in y], r["pct_clientes"], 0.4, label="% clientes", color=CINZA)
ax.barh([i - 0.2 for i in y], r["pct_receita"], 0.4, label="% receita", color=AZUL)
ax.set_yticks(list(y), r["segmento"]); ax.invert_yaxis(); ax.legend()
ax.set_title("Segmentos RFM: participação em clientes x receita")
fig.tight_layout(); fig.savefig(GRAF / "03_segmentos_rfm.png", dpi=150); plt.close(fig)

# 4. Parcelas
pc = res["03_parcelas_vs_ticket"]
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(pc["faixa_parcelas"], pc["valor_mediano"], color=AZUL)
ax.set_title("Valor mediano do pagamento no cartão por nº de parcelas (R$)")
fig.tight_layout(); fig.savefig(GRAF / "04_parcelas_vs_valor.png", dpi=150); plt.close(fig)
print("\ngráficos salvos em", GRAF)
