#Imprime blocos # horizontal

#for _ in range(3):
#    print("#")

#------------------------------------
#Imprime interrogações horizontal
"""
def main():
    print_row(4)

def print_row(width):
    print("?" * width)

main()
"""
#------------------------------------
#Imprime bloco - opção 1
"""def main():
    print_square(4)

def print_square(size):
    for i in range(size):
        for j in range(size):
            print("#", end="")
        print()
main()
"""
#------------------------------------
#Imprime bloco - opção 2
def main():
    print_square(4)

def print_square(size):
    for i in range(size):
        print("#"*size)

main()
