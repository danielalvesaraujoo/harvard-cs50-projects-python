def main ():
    variavel = input("Digite o nome da variável: ").strip()
    print("Variável: "+variavel)

    for c in variavel:
        if c.isupper() == True:
            print("_")
        print(c).lower()


main()
