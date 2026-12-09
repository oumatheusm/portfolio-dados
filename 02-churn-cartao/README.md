# Previsão de cancelamento de cartão de crédito (churn)

Análise exploratória e modelo preditivo em **Python** para identificar quais clientes de cartão de crédito têm mais chance de cancelar, e o que o banco pode fazer antes disso.

## Pergunta de negócio
Quais clientes têm maior risco de cancelar o cartão, e como o time de retenção deve priorizar as ações?

## Dados
10.127 clientes de cartão de um banco (dataset público *BankChurners*), com perfil, relacionamento e uso do cartão em 12 meses. **16,1% cancelaram.**

## Principais resultados
- **Uso do cartão é o sinal mais forte:** quem cancela faz 39% menos transações no ano (mediana 43 vs. 71) e tem saldo rotativo mediano zero.
- **Contato demais com o banco indica problema:** a taxa de churn sobe de 2% (0 contatos) para 34% (5 contatos). Com 6 contatos no ano, 100% cancelaram.
- **Poucos produtos com o banco** (1–2) dobram o churn em relação a quem tem 4 ou mais.
- Perfil demográfico (idade, renda, escolaridade) quase não diferencia quem cancela.
- **Modelo:** gradient boosting com AUC de 0,99 no teste (regressão logística: 0,92). Os **10% de clientes com maior risco concentram 62% de quem ia cancelar**, e os 20% de maior risco concentram 96%.

![Importância das variáveis](graficos/04_importancia.png)

## Recomendações
1. Rodar o modelo mensalmente e abordar o topo da lista de risco.
2. Criar um alerta de "esfriamento" (queda de transações entre trimestres, rotativo zerado) para disparar ofertas antes da inatividade.
3. Atendimento prioritário para quem tem 4 ou mais contatos no ano.
4. Cross-sell para clientes com 1–2 produtos.

## Limitações
A base não tem datas nem motivo do cancelamento, e parte das variáveis pode refletir um cliente que já está saindo, o que infla o AUC. Num cenário real, eu mediria o comportamento alguns meses antes do cancelamento e validaria o modelo em períodos futuros.

## Como rodar
```bash
pip install pandas scikit-learn seaborn matplotlib jupyter
python baixar_dados.py
jupyter notebook analise_churn.ipynb
```

**Técnicas:** limpeza e tratamento de dados (pandas), análise exploratória, pipeline do scikit-learn (padronização + one-hot encoding), regressão logística, gradient boosting, métricas AUC/PR-AUC/recall, importância por permutação, análise por decis de risco.
