import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few argumentes")

    caminho = sys.argv[1:]
    print(caminho)



main()
