import random


while True:
    try:
        level = int(input("Level: "))

        numero_aleatorio = random.randint(1,level)
        print(numero_aleatorio)

        break

    except ValueError:
        pass


