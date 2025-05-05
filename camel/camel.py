def main ():
    variavel = input("Digite o nome da variável: ").strip()
    print("Variável: "+variavel)

    for c in variavel:
        print(c)
        if c.isupper() == True:
            print("Entrou AQUI")


main()
