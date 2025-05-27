import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    caminho = sys.argv[1]

    if not caminho.endswith(".py"):
        sys.exit("Not a Python file")

    contador=0
    contador_comentario=0

    try:
        with open(caminho,"r") as file:
            for line in file:
                print("contador_comentario: ",contador_comentario)
                if contador_comentario == 0 and (line.startswith('"""') or line.endswith('"""')):
                    print("entrou if")
                    contador_comentario = 1
                elif contador_comentario == 1 and (line.startswith('"""') or line.endswith('"""')):
                    print("entrou elif")
                    contador_comentario = 0

                if contador_comentario == 0:
                    if line.startswith('#'):
                        continue
                    elif line.startswith('"""') or line.endswith('"""'):
                        contador_comentario += 1
                        continue
                    elif line.strip() == "":
                        continue
                    else:
                        contador += 1
                print("contador: ",contador)

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
