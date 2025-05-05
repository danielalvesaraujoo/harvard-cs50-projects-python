def main ():
    variavel = input("Digite o nome da variável: ").strip().title()
    #print(variavel)

    for c in variavel:
        print(c)
        if c.isupper() == True:
            print("Entrou AQUI")
        

main()
