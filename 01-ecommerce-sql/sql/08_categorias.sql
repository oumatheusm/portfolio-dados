-- Pergunta: quais categorias concentram a receita, e como está a satisfação nelas?
WITH nota AS (SELECT order_id, AVG(review_score) AS nota FROM avaliacoes GROUP BY 1)
SELECT
    COALESCE(t.product_category_name_english, pr.product_category_name, 'sem_categoria') AS categoria,
    COUNT(DISTINCT i.order_id)              AS pedidos,
    ROUND(SUM(i.price), 2)                  AS receita_produtos,
    ROUND(100.0 * SUM(i.price) / SUM(SUM(i.price)) OVER (), 1) AS pct_receita,
    ROUND(AVG(n.nota), 2)                   AS nota_media
FROM itens i
JOIN pedidos_validos p USING (order_id)
LEFT JOIN produtos pr USING (product_id)
LEFT JOIN traducao t USING (product_category_name)
LEFT JOIN nota n USING (order_id)
GROUP BY 1
ORDER BY receita_produtos DESC
LIMIT 10;
