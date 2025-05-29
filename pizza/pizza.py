import sys
from tabulate import tabulate
import csv

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    caminho = sys.argv[1]
    if not caminho.endswith(".csv"):
        sys.exit("Not a CSV file")

    cabecalhos = ["Sicilian Pizza","Small","Large"]
    tabela = []

    try:
        with open(caminho,"r") as file:
            for pizza, small, large in csv.reader(file):
                #tabela.append(line.rstrip())
                tabela.append({"pizza": pizza, "small":small, "large":large})
        #print(tabela)
        print(tabulate(tabela,tablefmt="grid"))

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
