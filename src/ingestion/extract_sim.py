from pathlib import Path

import requests

ANO = 2022
PASTA_BRONZE = Path("data/01_bronze/sim")
URL = (
    "https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SIM/csv/"
    f"Mortalidade_Geral_{ANO}_csv.zip"
)

PASTA_BRONZE.mkdir(parents=True, exist_ok=True)
arquivo = PASTA_BRONZE / f"Mortalidade_Geral_{ANO}_csv.zip"

print(f"Baixando {URL} ...")

with requests.get(URL, stream=True, timeout=120) as resposta:
    resposta.raise_for_status()
    with open(arquivo, "wb") as f:
        f.writelines(resposta.iter_content(chunk_size=1024 * 1024))

tamanho_mb = arquivo.stat().st_size / (1024 * 1024)
print(f"Salvo em: {arquivo} ({tamanho_mb:.1f} MB)")
