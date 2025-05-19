import random


while True:
    try:
        level = int(input("Level: "))
        numeros = [1:1000]
        numero_aleatorio = random.choice(numeros)
        print(numero_aleatorio)

        break

    except ValueError:
        pass


