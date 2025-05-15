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



import requests
from museum.artwork import get_artwork
from museum.artists import get_artists

def main():
    artwork = input("artwork: ")
    artworks = get_artwork(query=artwork, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")

    def get_artworks(query, limit):
        try:
            response = requests.get(
                "https://api.artic.edu/api/v1/artworks/search",
                {"q": query,  "limit": limit}
            )
            response.raise_for_status()
        except requests.HTTPError:
            print("Não foi possível competar a requisição!")
            return []

    content = response.json()
    return  [artwork['title'] for artwork in content["data"]]


main()
