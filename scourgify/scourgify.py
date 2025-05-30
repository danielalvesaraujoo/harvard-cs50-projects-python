import sys
import csv

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    caminho = sys.argv[1]
    if not caminho.endswith(".csv"):
        sys.exit("Not a CSV file")

    dados = []

    try:
        with open(caminho,"r") as file:

            with open("after.csv","w") as f:
                fieldnames = ['first','last','house']
                writer = csv.DictWriter(f,fieldnames=fieldnames)
                writer.writeheader()

                for line in csv.DictReader(file):
                    last, first = map(str.strip, line['name'].split(',', 1))
                    writer.writerow({'first':first, 'last':last, 'house':line['house']})


                #(f"{first},{last},{line['house']}")

    except FileNotFoundError:
        sys.exit(f"Could not reader {caminho}")
main()
