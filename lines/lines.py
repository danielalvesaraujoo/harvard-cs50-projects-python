import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")


    caminho = sys.argv[1]

    if not caminho.endswith(".py"):
        sys.exit("Not a Python file")

    

    print(caminho)




main()
