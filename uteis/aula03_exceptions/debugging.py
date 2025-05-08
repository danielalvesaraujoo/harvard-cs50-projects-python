def main ():
    heigth = int(input("Heigth: "))+1
    pyramid(heigth)

def pyramid(n):
    for i in range(n):
        print ("#" * i)

if __name__ == "__main__":
    main()
