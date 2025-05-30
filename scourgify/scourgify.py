import sys
import csv

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    if not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    dados = []

    try:
        with open(sys.argv[1],"r") as file:

            with open(sys.argv[2],"w") as f:
                writer = csv.DictWriter(f,fieldnames=['first','last','house'])
                writer.writeheader()

                for line in csv.DictReader(file):
                    nome = line['name'].split(',')
                    last = nome[0].strip()
                    first = nome[1].strip()
                    writer.writerow({'first':first, 'last':last, 'house':line['house']})

    except FileNotFoundError:
        sys.exit(f"Could not reader {caminho}")
main()
