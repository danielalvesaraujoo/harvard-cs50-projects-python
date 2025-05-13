def main():

    entrada()

def result(x,y):
    while True:
        try:
            return int((x/y)*100)
        except ZeroDivisionError:
            entrada()
        except ValueError:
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

main()
