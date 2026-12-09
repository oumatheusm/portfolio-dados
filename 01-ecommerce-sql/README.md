# Análise de e-commerce brasileiro com SQL

Análise de ~96 mil pedidos reais do marketplace **Olist** (jan/2017 a ago/2018) usando **SQL (DuckDB)** e Python para os gráficos.

## Perguntas de negócio
1. Como evoluíram receita, pedidos e ticket médio?
2. Como o cliente paga, e quanto se parcela no cartão?
3. O atraso na entrega derruba a satisfação?
4. Quantos clientes voltam a comprar? (recompra e coortes)
5. Como segmentar a base para ações de CRM? (RFM)
6. Quais categorias concentram a receita?

## Principais resultados
| Tema | Resultado |
|---|---|
| Crescimento | Receita mensal passou de ~R$ 127 mil (jan/17) para ~R$ 1 mi/mês em 2018; pico na Black Friday (nov/17: R$ 1,15 mi) |
| Pagamentos | **Cartão de crédito = 78,5% do valor**; 67% dos pagamentos no cartão são parcelados (média de 3,5x). Boleto = 18% |
| Parcelamento | Quanto maior o pedido, mais parcelas: mediana de R$ 68 à vista vs. R$ 205 em 7x ou mais |
| Logística x satisfação | Nota média cai de **4,29** (no prazo) para **1,70** (mais de 7 dias de atraso); 79% dessas notas são 1 ou 2 |
| Recompra | Só **3% dos clientes** compram mais de uma vez; nas coortes de 2017, só ~3% voltam em até 12 meses |
| RFM | "Novos de alto valor" e "Alto valor adormecido" são ~30% da base e ~56% da receita |

![Atraso x nota](graficos/02_atraso_vs_nota.png)
![Segmentos RFM](graficos/03_segmentos_rfm.png)

## Recomendações
- **Entrega é o maior alavanca de satisfação:** priorizar vendedores e rotas com mais atraso e avisar o cliente antes do prazo estourar.
- **Retenção é o grande gap:** com recompra de 3%, uma régua de relacionamento pós-compra (cupom de 2ª compra, recomendações) tem muito espaço.
- **Reativar o "Alto valor adormecido":** clientes que gastaram bem e sumiram há mais de um ano são o público mais barato de reconquistar.
- **Crédito parcelado é central:** para um banco ou fintech parceiro, oferecer parcelamento e crédito no checkout atinge a maior parte do valor transacionado.

## Como rodar
```bash
pip install duckdb pandas matplotlib
python baixar_dados.py     # baixa os CSVs públicos da Olist para data/
python rodar_analise.py    # roda as consultas, salva resultados/ e graficos/
```

## Estrutura
```
sql/          consultas comentadas (00 = criação das tabelas, 01–08 = análises)
resultados/   saída de cada consulta em CSV
graficos/     gráficos gerados
```

**Técnicas de SQL usadas:** JOINs entre 7 tabelas, CTEs, funções de janela (`NTILE`, `SUM() OVER`), `CASE WHEN`, agregações condicionais, análise de coorte e datas (`DATE_TRUNC`, `DATE_DIFF`).

**Dados:** [Brazilian E-Commerce Public Dataset by Olist](https://github.com/olist/work-at-olist-data), dados reais anonimizados.
