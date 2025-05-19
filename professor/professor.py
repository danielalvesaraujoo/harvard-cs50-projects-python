
while True:
    try:
        n = int(input("Level: "))
        if n < 1 or n > 3:
            pass
            print("Aqui")
            break
    except ValueError:
        pass
