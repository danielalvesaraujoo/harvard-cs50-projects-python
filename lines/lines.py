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
                print("Entrou 1 - contador_comentario: ",contador_comentario)
                print("contador: ",contador)
                if contador_comentario > 0 and line.endswith('"""'):
                    contador_comentario = 0
                else:
                    contador_comentario +=1

                if contador_comentario == 0:
                    print("Entrou 2 - contador_comentario: ",contador_comentario)
                    if line.startswith('#'):
                        continue
                    elif line.startswith('"""'):
                        contador_comentario += 1
                        continue
                    elif line.endswith('"""'):
                        contador_comentario = 0
                        continue
                    elif line.strip() == "":
                        continue
                    else:
                        contador += 1
            print("contador: ",contador)

    except FileNotFoundError:
        sys.exit("File does not exist")
main()
