"""Baixa as séries do SGS (Banco Central) usadas no projeto para a pasta data/."""
from pathlib import Path
import json
from urllib.request import urlopen

SERIES = {  # código SGS -> nome
    21129: "cartao_pf",       # Inadimplência - recursos livres - PF - cartão de crédito total (%)
    21084: "inad_pf_total",   # Inadimplência da carteira de crédito - PF - total (%)
    4189: "selic_aa",         # Selic acumulada no mês, anualizada base 252 (% a.a.)
    433: "ipca_mes",          # IPCA - variação mensal (%)
}
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{}/dados?formato=json&dataInicial=01/03/2011"

pasta = Path(__file__).parent / "data"
pasta.mkdir(exist_ok=True)
for codigo, nome in SERIES.items():
    dados = json.load(urlopen(URL.format(codigo)))
    linhas = ["data,valor"] + [f"{d['data']},{d['valor']}" for d in dados]
    (pasta / f"sgs_{codigo}_{nome}.csv").write_text("\n".join(linhas))
    print(f"{nome}: {len(dados)} meses")
