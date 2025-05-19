import random


while True:
    try:
        level = int(input("Level: "))

        numero_aleatorio = random.randit(1,level)
        print(numero_aleatorio)

        break

    except ValueError:
        pass


