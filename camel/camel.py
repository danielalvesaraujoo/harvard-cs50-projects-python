#CÓDIGO ENVIADO
def main ():
    variavel = input("Digite o nome da variável: ").strip()
    variavel_snake=""

    for letra in variavel:
        if letra.isupper() == True:
            variavel_snake = variavel_snake+"_"
        variavel_snake = variavel_snake + letra.lower()

    print(variavel_snake)

main()


"""
#OUTROS TESTES
def main ():
    variavel = input("Digite o nome da variável: ").strip()
    for letra in variavel:
        if letra.isupper():
            print("_"+letra.lower(),end="")
        else:
            print(letra,end="")
    print() #Imprime quebra de linha no final
main()
"""
