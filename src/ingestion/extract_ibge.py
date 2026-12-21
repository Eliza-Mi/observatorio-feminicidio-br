import json
from datetime import date
from pathlib import Path

import requests

PASTA_BRONZE = Path("data/01_bronze/ibge")

URL = (
    "https://servicodados.ibge.gov.br/api/v3/agregados/9514/periodos/2022/variaveis/93"
    "?localidades=N6[all]&classificacao=2[5]|287[100362]|286[113635]"
)

resposta = requests.get(URL, timeout=120)
resposta.raise_for_status()
print("Status:", resposta.status_code)

dados = resposta.json()
municipios = dados[0]["resultados"][0]["series"]
print("Municípios:", len(municipios))

PASTA_BRONZE.mkdir(parents=True, exist_ok=True)
arquivo = PASTA_BRONZE / f"populacao_feminina_municipios_{date.today()}.json"

with open(arquivo, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False)

print("Salvo em:", arquivo)
