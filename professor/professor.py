import random

def main():
    nivel = 0
    while True:
        try:
            nivel = get_level()
            if nivel >= 1 or nivel <= 3:

                #numero_aleatorio = generate_integer(nivel)
                #if numero_aleatorio >= 1 or numero_aleatorio <= 3:

                for exercicio in range(10):
                    x = generate_integer(nivel)
                    y = generate_integer(nivel)
                    resultado = x + y
                    contador = 0
                    pontos = 0
                    while True:
                        try:


                            if pontos == 10:
                                print("pontos: ",pontos)
                                break

                            resposta = int(input(f"resposta {x} + {y} = "))

                            if (resposta == resultado):
                                contador = 0
                                pontos += 1
                                #print("Acerto miseravi")
                                break
                            else:
                                contador += 1
                                print("EEE")
                                if contador == 3:
                                    print(f"{x} + {y} = {resultado}")
                                    break
                                raise ValueError

                        except ValueError:
                            print("EEE")
                            pass

                break
                #else:
                    #raise ValueError
            else:
                raise ValueError
        except ValueError:
            pass


def get_level():
    return int(input("Level: "))

def generate_integer(level):
    if level == 1:
        return random.randint(1,9)
    elif level == 2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)

if __name__ == "__main__":
    main()


