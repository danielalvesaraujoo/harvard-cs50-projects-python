import random


def main():

    n = 0

    while True:
        try:
            n = get_level()
            if n >= 1 or n <= 3:

                numero_aleatorio = generate_integer(n)
                if numero_aleatorio >= 1 or numero_aleatorio <= 3:
                    print("Aqui")
                    problemas = random.()
                    #while i=0, i<10, i++
                    break
                else
                    raise ValueError
            else:
                raise ValueError
        except ValueError:
            pass


def get_level(n):
    return int(input("Level: "))


def generate_integer(level):
    return random.randint(1,level)


if __name__ == "__main__":
    main()


