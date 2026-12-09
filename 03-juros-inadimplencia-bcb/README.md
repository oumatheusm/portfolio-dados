# Juros x inadimplência do cartão de crédito (dados do Banco Central)

Análise de séries temporais oficiais do Banco Central para responder: **quando a Selic sobe, a inadimplência do cartão de crédito sobe junto? Com quantos meses de atraso?**

## Dados
188 meses (mar/2011 a out/2026) do Sistema Gerenciador de Séries Temporais (SGS) do BCB:

| Código SGS | Série |
|---|---|
| 21129 | Inadimplência da carteira de crédito com recursos livres – PF – cartão de crédito total (%) |
| 21084 | Inadimplência da carteira de crédito – PF – total (%) |
| 4189 | Selic acumulada no mês, anualizada base 252 (% a.a.) |
| 433 | IPCA – variação mensal (%) |

Inadimplência = % da carteira com pelo menos uma parcela em atraso acima de 90 dias.

## Principais resultados
- **A Selic aparece na inadimplência do cartão com cerca de 6 meses de atraso.** A correlação entre as variações em 12 meses sobe de 0,52 (sem defasagem) para **0,80 com 6 meses de defasagem**.
- **Cada +1 p.p. na Selic em 12 meses está associado a cerca de +0,32 p.p. na inadimplência do cartão 6 meses depois** (regressão linear simples).
- **A inadimplência do cartão chegou a 10,08% em out/2026, a maior da série** desde 2011. A mínima foi 3,79% em abr/2021.
- A inadimplência do cartão é, em média, **1,76 vez** a inadimplência do crédito total de pessoas físicas.
- A Selic começou a cair em mar/2026. Se o padrão histórico se repetir, a inadimplência do cartão tende a perder força ao longo de 2027, mas isso é uma hipótese, não uma previsão.

![Selic x inadimplência](graficos/01_selic_vs_inadimplencia.png)
![Correlação por defasagem](graficos/02_correlacao_por_defasagem.png)
![Dispersão defasada](graficos/03_dispersao_defasada.png)

## O que isso significa para um banco
- **Política de crédito:** ciclos de alta da Selic são um sinal antecipado para revisar limites e regras de concessão do cartão antes que a inadimplência apareça na carteira.
- **Provisão:** a defasagem de cerca de 6 meses dá tempo para ajustar provisões para perdas.
- **Cobrança e renegociação:** reforçar a régua de cobrança e oferecer parcelamento da fatura quando a Selic sobe, porque o rotativo do cartão fica mais caro.

## Limitações
- Correlação não é causalidade: desemprego, renda, programas de renegociação e a pandemia também afetam a inadimplência.
- **2020–2021 foi uma exceção:** a inadimplência caiu mesmo com juros baixos, por causa do auxílio emergencial e das renegociações.
- Séries com tendência podem ter correlação alta por acaso. Por isso também usei as variações em 12 meses, que reduzem esse efeito.

## Dashboard
O arquivo `dashboard.html` é um painel interativo (Plotly): abra no navegador. Tem filtro de período e o gráfico de correlação por defasagem.

## Como rodar
```bash
pip install pandas numpy matplotlib
python baixar_dados.py   # baixa as séries atualizadas da API do Banco Central
python analise.py        # gera resultados/, graficos/ e dashboard.html
```

**Técnicas:** consumo de API pública (JSON), tratamento de séries temporais com pandas, IPCA acumulado em 12 meses e juro real, correlação com defasagem (lag), variação em 12 meses para reduzir tendência, regressão linear simples, visualização interativa com Plotly.
