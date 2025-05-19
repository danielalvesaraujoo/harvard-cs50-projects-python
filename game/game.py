import random


while True:
    try:
        n = int(input("Level: "))

        numero_aleatorio = random.randint(1,n)
        print(numero_aleatorio)

        while True:
            try:
                palpite = int(input("Guess: "))

                if palpite > 0 and palpite <= n:
                    if palpite < numero_aleatorio:
                        print("Too small!")
                        pass
                    elif palpite > numero_aleatorio:
                        print("Too large!")
                        pass
                    else:
                        print("Just right!")
                        break
                else:
                    pass
            except ValueError:
                pass

        break

    except ValueError:
        pass


