def main ():
    heigth = int(input("Heigth: "))
    pyramid(heigth)

def pyramid(n):
    for i in range(n):
        print ("#" * (i+1))

if __name__ == "__main__":
    main()
