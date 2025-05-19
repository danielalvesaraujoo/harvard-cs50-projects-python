import random

def main():
    nivel = 0
    while True:
        try:
            nivel = get_level()
            if nivel >= 1 or nivel <= 3:

                numero_aleatorio = generate_integer(n)
                if numero_aleatorio >= 1 or numero_aleatorio <= 3:
                    print("Aqui")
                    for exercicio in range(10):
                        x = generate_integer(level)
                        y = generate_integer(level)
                        resultado = x + y
                        contador = 0
                        while True:
                            try:
                                if contador == 3:
                                    print("resultdo: ",resultdo)
                                    break

                                resposta = input("resposta: ")

                                if (resposta == resultado):
                                    print("Acerto miseravi")
                                    break
                                else:
                                    contador += 1
                                    raise ValueError

                            except ValueError:
                                pass

                    break
                else:
                    raise ValueError
            else:
                raise ValueError
        except ValueError:
            pass


def get_level():
    return int(input("Level: "))

def generate_integer(level):
    return random.randint(1,level)

if __name__ == "__main__":
    main()


