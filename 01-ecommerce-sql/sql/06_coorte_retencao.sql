-- Pergunta: de cada turma de novos clientes (coorte = mês da 1ª compra),
-- quantos % compraram de novo em até 3, 6 e 12 meses?
WITH primeira AS (
    SELECT customer_unique_id, MIN(order_purchase_timestamp) AS dt_primeira
    FROM pedidos_validos
    GROUP BY 1
),
recompra AS (
    SELECT f.customer_unique_id,
           DATE_TRUNC('month', f.dt_primeira)::DATE AS coorte,
           MIN(DATE_DIFF('day', f.dt_primeira, p.order_purchase_timestamp)) AS dias_ate_recompra
    FROM primeira f
    LEFT JOIN pedidos_validos p
      ON p.customer_unique_id = f.customer_unique_id
     AND p.order_purchase_timestamp > f.dt_primeira + INTERVAL 1 DAY  -- ignora pedidos "duplicados" no mesmo dia
    GROUP BY 1, 2
)
SELECT
    coorte,
    COUNT(*) AS novos_clientes,
    ROUND(100.0 * AVG(CASE WHEN dias_ate_recompra <= 90  THEN 1 ELSE 0 END), 2) AS pct_recompra_3m,
    ROUND(100.0 * AVG(CASE WHEN dias_ate_recompra <= 180 THEN 1 ELSE 0 END), 2) AS pct_recompra_6m,
    ROUND(100.0 * AVG(CASE WHEN dias_ate_recompra <= 365 THEN 1 ELSE 0 END), 2) AS pct_recompra_12m
FROM recompra
WHERE coorte <= '2017-08-01'   -- só coortes com 12 meses completos de observação
GROUP BY 1
ORDER BY 1;
