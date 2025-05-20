import sys
import json
import requests

try:
    quantidade = float(sys.argv[1])

    if len(sys.argv) == 1:
        sys.exit("Missing command-line argument")

except ValueError:
    sys.exit("Command-line argument is not a number")



try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=7d9360f66f08942cd78235f2f0dd69d8d37ae8cc20a3538b3e68f409cd1f6365")
    #print(json.dumps(response.json(), indent=2))
    dados = response.json()
    usd_price = float(dados["data"]["priceUsd"])
    #print("Valor: ",usd_price)
    print(f"${quantidade*usd_price:,.4f}")

except requests.RequestException:
    print("Erro API")


