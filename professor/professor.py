
while True:
    try:
        n = int(input("Level: "))
        if n < 1 or n > 3:
            raise ValueError
        else:
            print("Aqui")
            break
    except ValueError:
        pass
