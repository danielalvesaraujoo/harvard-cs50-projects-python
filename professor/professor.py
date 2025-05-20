import random

def main():
    nivel = 0



    nivel = int(get_level())

    pontos = 0
    for exercicio in range(10):
        x = generate_integer(nivel)
        y = generate_integer(nivel)
        resultado = x + y
        contador = 0
        while True:
            try:
                resposta = int(input(f"resposta {x} + {y} = "))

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

    print("score: ",pontos)

def get_level():
        try:
            entrada = int(input("Level: "))
            if nivel >= 1 and nivel <= 3:
                return entrada
                break
            else:
                raise ValueError
        except ValueError:
            pass



def generate_integer(level):
    if level == 1:
        return int(random.randint(1,9))
    elif level == 2:
        return int(random.randint(10,99))
    else:
        return int(random.randint(100,999))

if __name__ == "__main__":
    main()


