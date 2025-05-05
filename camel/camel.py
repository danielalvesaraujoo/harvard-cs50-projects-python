def main ():
    variavel = input("Digite o nome da variável: ").strip().title()
    #print(variavel)

    for c in variavel:
        if c.isupper() == True:
            print("Entrou AQUI")
        print(c)

main()
