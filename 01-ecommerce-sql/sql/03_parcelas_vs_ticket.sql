-- Pergunta: pedidos mais caros são mais parcelados? (só cartão de crédito)
SELECT
    CASE
        WHEN payment_installments = 1  THEN '1x (à vista)'
        WHEN payment_installments <= 3 THEN '2-3x'
        WHEN payment_installments <= 6 THEN '4-6x'
        ELSE '7x ou mais'
    END                                  AS faixa_parcelas,
    COUNT(*)                             AS pagamentos,
    ROUND(AVG(payment_value), 2)         AS valor_medio,
    ROUND(MEDIAN(payment_value), 2)      AS valor_mediano
FROM pagamentos pg
JOIN pedidos_validos p USING (order_id)
WHERE payment_type = 'credit_card' AND payment_installments >= 1
GROUP BY 1
ORDER BY MIN(payment_installments);
