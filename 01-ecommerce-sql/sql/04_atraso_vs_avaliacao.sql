-- Pergunta: o atraso na entrega derruba a nota que o cliente dá?
WITH entregas AS (
    SELECT
        p.order_id,
        DATE_DIFF('day', p.order_estimated_delivery_date, p.order_delivered_customer_date) AS dias_atraso
    FROM pedidos_validos p
    WHERE p.order_delivered_customer_date IS NOT NULL
),
nota AS (
    -- alguns pedidos têm mais de uma avaliação: fica a média
    SELECT order_id, AVG(review_score) AS nota
    FROM avaliacoes
    GROUP BY order_id
)
SELECT
    CASE
        WHEN dias_atraso <= 0  THEN '1. No prazo ou antes'
        WHEN dias_atraso <= 3  THEN '2. 1 a 3 dias de atraso'
        WHEN dias_atraso <= 7  THEN '3. 4 a 7 dias de atraso'
        ELSE                        '4. Mais de 7 dias de atraso'
    END                                         AS situacao_entrega,
    COUNT(*)                                    AS pedidos,
    ROUND(AVG(n.nota), 2)                       AS nota_media,
    ROUND(100.0 * AVG(CASE WHEN n.nota <= 2 THEN 1 ELSE 0 END), 1) AS pct_notas_1_ou_2
FROM entregas e
JOIN nota n USING (order_id)
GROUP BY 1
ORDER BY 1;
