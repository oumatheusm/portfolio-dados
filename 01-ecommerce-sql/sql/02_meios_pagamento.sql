-- Pergunta: como os clientes pagam? Quanto se parcela no cartão?
-- Relevante para bancos/fintechs: mostra o peso do crédito parcelado no varejo online.
WITH pag AS (
    SELECT pg.*
    FROM pagamentos pg
    JOIN pedidos_validos p USING (order_id)
)
SELECT
    payment_type                                   AS meio_pagamento,
    COUNT(DISTINCT order_id)                       AS pedidos,
    ROUND(100.0 * SUM(payment_value) / SUM(SUM(payment_value)) OVER (), 1) AS pct_valor,
    ROUND(AVG(payment_value), 2)                   AS valor_medio,
    ROUND(AVG(payment_installments), 1)            AS parcelas_medias,
    ROUND(100.0 * AVG(CASE WHEN payment_installments > 1 THEN 1 ELSE 0 END), 1) AS pct_parcelado
FROM pag
GROUP BY 1
ORDER BY pct_valor DESC;
