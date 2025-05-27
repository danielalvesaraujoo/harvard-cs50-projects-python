import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    caminho = sys.argv[1:]
    print(caminho)

    if caminho.endswith(".py") == False:
        sys.exit("Not a Python file")





main()
