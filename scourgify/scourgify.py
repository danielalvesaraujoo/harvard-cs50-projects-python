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
            for line in csv.DictReader(file):
                print(line[name])
                #name = line[0].split(",")
                #first, last = line[0].split(",")
                #dados.append({"first": first, "last": last, "house":line[1]})

        #saida =
        #print(f"Firts: {first} | Last: {last} | House: {house}")

        #with open("saida.txt","w") as f:
            #f.writelines(saida)


    except FileNotFoundError:
        sys.exit("File does not exist")
main()
