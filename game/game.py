import random


while True:
    try:
        level = int(input("Level: "))

        numero_aleatorio[1:level] = random.choice([1:level])
        print(numero_aleatorio)

        break

    except ValueError:
        pass


