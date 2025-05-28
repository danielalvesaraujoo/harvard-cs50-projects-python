import sys
from tabulate import tabulate

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    caminho = sys.argv[1]
    if not caminho.endswith(".py"):
        sys.exit("Not a Python file")

    cabecalhos = []
    tabela = []

    try:
        with open(caminho,"r") as file:
            for line in file:
                tabela.append(line.rstrip())

        print(tabulate(tabela))

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
