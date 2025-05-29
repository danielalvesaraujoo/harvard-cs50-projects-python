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

    tabela = []


    try:
        with open(caminho,"r") as file:
            for line in csv.reader(file):
                tabela.append({"pizza": line[0], "small":line[1], "large":line[2]})
            cabecalho=["pizza","small","large"]
        print(tabulate(tabela,cabecalho,tablefmt="grid"))

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
