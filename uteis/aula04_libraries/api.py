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

from uteis.aula04_libraries.museum.artwork import get_artworks
from uteis.aula04_libraries.museum.artists import get_artists

def main():
    opcao = int(input("1-artists ou 2-artwork: "))

    if opcao == 1:
        artist = input("artists: ")
        artists = get_artists(query=artist, limit=3)
        for artist in artists:
            print(f"* {artist}")
    else:
        artwork = input("artwork: ")
        artworks = get_artworks(query=artwork, limit=3)
        for artwork in artworks:
            print(f"* {artwork}")

main()

