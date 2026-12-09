-- Pergunta: como evoluíram receita, pedidos e ticket médio mês a mês?
SELECT
    DATE_TRUNC('month', p.order_purchase_timestamp)::DATE AS mes,
    COUNT(*)                                              AS pedidos,
    ROUND(SUM(v.valor_total), 2)                          AS receita,
    ROUND(AVG(v.valor_total), 2)                          AS ticket_medio,
    COUNT(DISTINCT p.customer_unique_id)                  AS clientes_ativos
FROM pedidos_validos p
JOIN valor_pedido v USING (order_id)
GROUP BY 1
ORDER BY 1;
