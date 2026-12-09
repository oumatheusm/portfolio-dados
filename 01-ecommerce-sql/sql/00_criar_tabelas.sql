-- Carrega os CSVs públicos da Olist como tabelas no DuckDB.
-- Os arquivos ficam em data/ (veja o README para baixar).
CREATE OR REPLACE TABLE pedidos     AS SELECT * FROM read_csv_auto('data/olist_orders_dataset.csv');
CREATE OR REPLACE TABLE clientes    AS SELECT * FROM read_csv_auto('data/olist_customers_dataset.csv');
CREATE OR REPLACE TABLE itens       AS SELECT * FROM read_csv_auto('data/olist_order_items_dataset.csv');
CREATE OR REPLACE TABLE pagamentos  AS SELECT * FROM read_csv_auto('data/olist_order_payments_dataset.csv');
CREATE OR REPLACE TABLE avaliacoes  AS SELECT * FROM read_csv_auto('data/olist_order_reviews_dataset.csv');
CREATE OR REPLACE TABLE produtos    AS SELECT * FROM read_csv_auto('data/olist_products_dataset.csv');
CREATE OR REPLACE TABLE traducao    AS SELECT * FROM read_csv_auto('data/product_category_name_translation.csv');

-- Base analítica: só pedidos entregues entre jan/2017 e ago/2018
-- (meses fora dessa janela têm poucos pedidos e distorcem as tendências).
CREATE OR REPLACE VIEW pedidos_validos AS
SELECT p.*, c.customer_unique_id, c.customer_state
FROM pedidos p
JOIN clientes c USING (customer_id)
WHERE p.order_status = 'delivered'
  AND p.order_purchase_timestamp >= '2017-01-01'
  AND p.order_purchase_timestamp <  '2018-09-01';

-- Valor de cada pedido = soma dos itens + frete
CREATE OR REPLACE VIEW valor_pedido AS
SELECT order_id, SUM(price) AS valor_produtos, SUM(freight_value) AS valor_frete,
       SUM(price + freight_value) AS valor_total
FROM itens
GROUP BY order_id;
