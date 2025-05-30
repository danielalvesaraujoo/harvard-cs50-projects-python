import sys

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    if (not sys.argv[1].lower().endswith((".jpeg", ".jpg", ".png"))) or (not sys.argv[2].lower().endswith((".jpeg", ".jpg", ".png"))):
        sys.exit("Invalid Input")
    if sys.argv[1].lower().endswith() <> sys.argv[2].lower().endswith():
        sys.exit("Input and output hava different extendions")

    try:
        with open(sys.argv[1],"r") as file:

            with open(sys.argv[2],"w") as f:
                writer = csv.DictWriter(f,fieldnames=['first','last','house'])
                writer.writeheader()



    except FileNotFoundError:
        sys.exit(f"Could not reader {caminho}")
main()
