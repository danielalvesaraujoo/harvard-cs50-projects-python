import inflect

p = inflect.engine()

family = []

while True:
        try:
                kname = input("Name: ")
                family.append(kname)
        except EOFError:
                print("Adieu, adieu, to",p.join(family))
                break

"""
    nomes = []
    while True:
        try:
            name = input("Name: ")
            nomes.append(name)

        except EOFError:
            print()
            texto = "Adiel, adiel, a "
            quantidade_falta = len(nomes)
            #print("quantidade_falta: ",quantidade_falta)
            contador = 0
            for n in nomes:

                if contador == 0:
                    texto += n
                else:
                    if quantidade_falta == 1:
                        texto += " and " +n
                    else:
                        texto += " , " +n

                contador += 1
                quantidade_falta -= 1

            print(texto)
            break
"""



