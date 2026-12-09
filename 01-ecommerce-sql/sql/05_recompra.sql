-- Pergunta: quantos clientes voltam a comprar?
WITH compras AS (
    SELECT customer_unique_id, COUNT(DISTINCT order_id) AS n_pedidos
    FROM pedidos_validos
    GROUP BY 1
)
SELECT
    COUNT(*)                                                        AS clientes,
    SUM(CASE WHEN n_pedidos >= 2 THEN 1 ELSE 0 END)                 AS clientes_recorrentes,
    ROUND(100.0 * AVG(CASE WHEN n_pedidos >= 2 THEN 1 ELSE 0 END), 2) AS pct_recompra
FROM compras;
