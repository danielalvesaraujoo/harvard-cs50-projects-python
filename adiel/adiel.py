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

                if contador == 0:
                    texto += n
                else:
                    if quantidade_falta == 0:
                        texto += " and " +n
                    else:
                        texto += " , " +n


                contador += 1
                quantidade_falta -= 1

            print(texto)
            break


main()
