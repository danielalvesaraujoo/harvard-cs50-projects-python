import random


while True:
    try:
        level = int(input("Level: "))
        numero_aleatorio = int(random.random())
        print(numero_aleatorio)

        break

    except ValueError:
        pass


