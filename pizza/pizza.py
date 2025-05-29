import sys
from tabulate import tabulate
import csv

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    caminho = sys.argv[1]

    cabecalhos = ["Sicilian Pizza","Small","Large"]
    tabela = []

    try:
        with open(caminho,"r") as file:
            for line in file:
                #tabela.append(line.rstrip())
                tabela.append({"pizza": line[0], "small":line[1], "large":line[2]})
        print(tabela)
        print(tabulate(tabela))

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
