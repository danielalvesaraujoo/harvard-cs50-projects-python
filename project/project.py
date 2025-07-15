import requests

def main():
    ingredientes = ["tomato", "cheese", "basil"]
    receitas = buscar_receitas_por_ingredientes(ingredientes, numero_receitas=3)

    for receita in receitas:
        print(f"Receita: {receita['title']}")
        print(f"Usa ingredientes encontrados: {receita['usedIngredientCount']}")
        print(f"Usa ingredientes faltantes: {receita['missedIngredientCount']}")
        print(f"Link da receita: https://spoonacular.com/recipes/{receita['title'].replace(' ', '-')}-{receita['id']}")
        print("-" * 40)


def buscar_receitas_por_ingredientes(ingredientes, numero_receitas=5):
    """
    Busca receitas na Spoonacular usando o endpoint findByIngredients.

    ingredientes: lista de strings, ingredientes separados
    numero_receitas: número máximo de receitas a retornar

    Retorna: lista de receitas (dicionários)
    """
    url = "https://api.spoonacular.com/recipes/findByIngredients"
    params = {
        "apiKey": API_KEY,
        "ingredients": ",".join(ingredientes),
        "number": numero_receitas,
        "ranking": 1  # 1 = maximiza o uso dos ingredientes fornecidos
    }

    resposta = requests.get(url, params=params)
    if resposta.status_code == 200:
        return resposta.json()
    else:
        print(f"Erro na API: {resposta.status_code} - {resposta.text}")
        return []


def function_2():
    ...


def function_n():
    ...


if __name__ == "__main__":
    main()
