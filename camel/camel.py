def main ():
    variavel = input("Digite o nome da variável: ").strip().capitalize().title()
    print(variavel)

    for c in variavel:
        #if
        print(c, end="")

main()
