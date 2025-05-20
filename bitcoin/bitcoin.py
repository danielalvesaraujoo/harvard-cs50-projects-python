import sys
import json
import requests

try:
    quantidade = float(sys.argv[1])
except ValueError:
    sys.exit("Error")

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=7d9360f66f08942cd78235f2f0dd69d8d37ae8cc20a3538b3e68f409cd1f6365")
    print(json.dumps(response.json(), indent=2))
    dados = response.json()
    #for result in o ["data"]:
        #print(result["priceUsd"])
    usd_price = float(dados["data"]["priceUsd"])
    print("Valor: ",usd_price)
    print(f"{quantidade*usd_price:,.2f}")

except requests.RequestException:
    print("Erro API")


