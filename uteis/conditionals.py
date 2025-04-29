def main ():
    dificuldade = input("D-Difícil ou F-Fácil?")
    if not (dificuldade == "D" or dificuldade == "F"):
        print("Entre uma dificuldade válida")
        return

    jogadores = input("1 ou 2 jogadores?")
    if not (jogadores == "1" or jogadores == "2"):
        print("insira um número válido de jogadores")
        return


    if dificuldade == "D" and jogadores == "2":
            recomendado("Poker")
    elif dificuldade == "D" and jogadores == "1":
            recomendado("Klondike")
    elif dificuldade == "F" and jogadores == "2":
            recomendado("Hearts")
    else:
          recomendado("Clock")


def recomendado(game):
    print("Você gosta",game)

main()
