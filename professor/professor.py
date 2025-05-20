import random

def main():
    nivel = get_level()
    print("nivel :",nivel)
    pontos = 0
    for exercicio in range(10):
        x = generate_integer(nivel)
        y = generate_integer(nivel)
        print("x: ",x,", y: ",y)
        resultado = x + y
        contador = 0
        while True:
            try:
                resposta = int(input(f"{x} + {y} = "))

                #acerto
                if (resposta == resultado):
                    contador = 0
                    pontos += 1
                    break

                #erro
                else:
                    contador += 1
                    raise ValueError

            except ValueError:
                print("EEE")
                if contador == 3:
                        print(f"{x} + {y} = {resultado}")
                        break
                else:
                    pass

    print("Score:",pontos)

def get_level():
    while True:
        try:
            nivel = int(input("Level: "))
            if nivel >= 1 and nivel <= 3:
                break
            else:
                raise ValueError
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        return random.randint(0,9)
    elif level == 2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)

if __name__ == "__main__":
    main()


