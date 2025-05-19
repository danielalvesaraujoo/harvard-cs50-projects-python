def main():

    nomes = []

    while True:
        try:
            name = input("name: ")
            nomes.append(name)

        except EOFError:
            print()
            texto = "Adiel, adiel, a "
            contador = len(nomes)
            for n in nomes:
                contador -= 1
                print("Contador: ", contador)
                if contador == 0:
                    texto += ", " +n
                elif contador == 1:
                    texto += " and " +n
                elif contador > 1:
                    texto += n


                print(texto)


            break


main()
