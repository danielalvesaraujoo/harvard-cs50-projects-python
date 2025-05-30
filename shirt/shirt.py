import sys

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    extensao1 = sys.argv[0].lower().rsplit('.', 1)[-1]
    extensao2 = sys.argv[1].lower().rsplit('.', 1)[-1]

    print(extensao1)
    print(extensao2)
    sys.exit()
    if (not sys.argv[1].lower().endswith((".jpeg", ".jpg", ".png"))) or (not sys.argv[2].lower().endswith((".jpeg", ".jpg", ".png"))):
        sys.exit("Invalid Input")
    if extensao1 <> extensao2:
        sys.exit("Input and output hava different extendions")

    try:
        with open(sys.argv[1],"r") as file:

            with open(sys.argv[2],"w") as f:
                writer = csv.DictWriter(f,fieldnames=['first','last','house'])
                writer.writeheader()



    except FileNotFoundError:
        sys.exit(f"Could not reader {caminho}")
main()
