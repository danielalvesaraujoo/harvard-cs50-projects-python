#-----JOGO CAÇA PALAVRAS-----1
"""
WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Bem vindo ao Caça Palavra!")
    print("Suas letras são: A I P C R H G")

    while len (WORDS) > 0:
        print(f"{len(WORDS)} palavras restantes!")
        guess = input("Adivinhe uma palavra: ")

        if guess == "GRAPICH":
            WORDS.clear()
            print("Você ganhou!")

        if guess in WORDS.keys():
            points = WORDS.pop(guess) #pop = remove do dicionário
            print(f"Boa jogada! Você marcou {points} pontos.")

main()
"""

#-----JOGO CAÇA PALAVRAS-----2

WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Bem vindo ao Caça Palavra!")
    for word, points in WORDS.items():
        print(f"{word}) valeu a pena {points} pontos.")

main()
