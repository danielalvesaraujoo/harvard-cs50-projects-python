import random


def main():

    n = 0

    while True:
        try:
            n = get_level()
            numero_aleatorio = generate_integer(n)
            if n < 1 or n > 3:
                raise ValueError
            else:
                print("Aqui")
                while i=0, i<10, i++

                break
        except ValueError:
            pass


def get_level(n):
    return int(input("Level: "))


def generate_integer(level):
    return random.randint(1,level)


if __name__ == "__main__":
    main()


