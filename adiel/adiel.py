def main():

    nomes = []

    while True:
        try:
            name = input("name: ")
            nomes.append(name)

        except EOFError:
            print()
            texto = "Adiel, adiel, a "
            quantidade_falta = len(nomes)
            contador = 0
            for n in nomes:
                #print("Contador: ", contador)
                #print("quantidade_falta: ", quantidade_falta)

                if contador == 0:
                    texto += n
                else:
                    texto = texto.replace(" and ",", ")
                    texto += " and " +n

                print(texto)
                contador += 1
                quantidade_falta -= 1


            break


main()
