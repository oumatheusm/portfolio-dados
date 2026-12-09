"""Baixa o dataset público BankChurners para a pasta data/."""
from pathlib import Path
from urllib.request import urlretrieve

URL = "https://raw.githubusercontent.com/catherinedaou/bankchurners/main/BankChurners.csv"
pasta = Path(__file__).parent / "data"
pasta.mkdir(exist_ok=True)
destino = pasta / "BankChurners.csv"
if not destino.exists():
    urlretrieve(URL, destino)
print("ok")
