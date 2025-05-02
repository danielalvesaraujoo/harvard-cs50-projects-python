WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5}

def main():
    print("Bem vindo ao Caça Palavra!")
    print("Suas letras são: A I P C R H G")

    while len (WORDS) > 0:
        print(f"{len(WORDS)} palavras restantes!")
        guess = input("Adivinhe uma palavra: ")

        if guess in WORDS.keys():
            points = WORDS.pop(guess)
            print(f"Boa jogada! Você marcou {points} pontos.")

main()
