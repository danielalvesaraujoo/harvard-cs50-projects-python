"""def main():

    entrada()

def result(x,y):
    while True:
        try:
            return int((x/y)*100)
        except (ZeroDivisionError,ValueError):
            entrada()

def entrada():
    fracao = input("Insira a fração: ").strip()
    x = int(fracao[0:1])
    y = int(fracao[2:3])
    resultado = result(x,y)

    if resultado == 0:
        print("E")
    elif resultado >= 99:
        print("F")
    else:
        print(resultado,"%",sep="")

main()"""

#-------------
def main():

    percentual = entrada()
    print(percentual)

def entrada():
    while True:
        try:
            fracao = input("Insira a fração: ").strip()
            x = int(fracao[0:1])
            y = int(fracao[2:3])

            resultado = int((x/y)*100)

            if y==0 or x>y:
                raise ValueError

            if resultado <= 1:
                print("E")
            elif resultado >= 99:
                print("F")
            else:
                print(resultado,"%",sep="")

        except (ZeroDivisionError,ValueError):
            pass

main()

