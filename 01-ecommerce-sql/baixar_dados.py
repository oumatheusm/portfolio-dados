"""Baixa os CSVs públicos da Olist (repositório oficial no GitHub) para a pasta data/."""
from pathlib import Path
from urllib.request import urlretrieve

BASE = "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/"
ARQUIVOS = [
    "olist_orders_dataset.csv", "olist_customers_dataset.csv", "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv", "olist_order_reviews_dataset.csv",
    "olist_products_dataset.csv", "product_category_name_translation.csv",
]

pasta = Path(__file__).parent / "data"
pasta.mkdir(exist_ok=True)
for nome in ARQUIVOS:
    destino = pasta / nome
    if not destino.exists():
        print("baixando", nome)
        urlretrieve(BASE + nome, destino)
print("ok")
