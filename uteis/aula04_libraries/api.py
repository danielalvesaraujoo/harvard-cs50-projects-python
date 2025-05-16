"""import requests

def main():
    print("Pesquisa de Art")
    artist = input("Artist: ")

    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            {"q": artist}
        )
        response.raise_for_status()
    except requests.HTTPError:
        print("Não foi possível competar a requisição!")
        return

    content = response.json()
    for artwork in content["data"]:
        print(f"* {artwork['title']}")


main()
"""

from artwork import get_artworks

def main():
    artwork = input("artwork: ")
    artworks = get_artworks(query=artwork, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")

main()

