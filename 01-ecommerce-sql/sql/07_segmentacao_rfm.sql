-- Pergunta: como segmentar a base para ações de CRM?
-- RFM = Recência (dias desde a última compra), Frequência (nº de pedidos), Valor (gasto total).
-- Cada dimensão vira nota de 1 a 5 por quintil (NTILE). Data de referência: 01/09/2018.
WITH base AS (
    SELECT
        p.customer_unique_id,
        DATE_DIFF('day', MAX(p.order_purchase_timestamp), TIMESTAMP '2018-09-01') AS recencia_dias,
        COUNT(DISTINCT p.order_id)                                               AS frequencia,
        SUM(v.valor_total)                                                       AS valor
    FROM pedidos_validos p
    JOIN valor_pedido v USING (order_id)
    GROUP BY 1
),
notas AS (
    SELECT *,
        6 - NTILE(5) OVER (ORDER BY recencia_dias)  AS r,   -- comprou há pouco = nota alta
        CASE WHEN frequencia >= 2 THEN 5 ELSE 1 END AS f,   -- 97% compram só 1 vez, então F é binário
        NTILE(5) OVER (ORDER BY valor)              AS m
    FROM base
),
segmentos AS (
    SELECT *,
        CASE
            WHEN f = 5 AND r >= 4             THEN 'Campeões'
            WHEN f = 5                        THEN 'Recorrentes em risco'
            WHEN r >= 4 AND m >= 4            THEN 'Novos de alto valor'
            WHEN r >= 4                       THEN 'Novos'
            WHEN r <= 2 AND m >= 4            THEN 'Alto valor adormecido'
            ELSE                                   'Baixo engajamento'
        END AS segmento
    FROM notas
)
SELECT
    segmento,
    COUNT(*)                              AS clientes,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_clientes,
    ROUND(100.0 * SUM(valor) / SUM(SUM(valor)) OVER (), 1) AS pct_receita,
    ROUND(AVG(recencia_dias))             AS recencia_media_dias,
    ROUND(AVG(valor), 2)                  AS gasto_medio
FROM segmentos
GROUP BY 1
ORDER BY pct_receita DESC;
