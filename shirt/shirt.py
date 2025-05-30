import sys
from PIL import Image

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    extensao1 = sys.argv[1].lower().rsplit('.', 1)[-1]
    extensao2 = sys.argv[2].lower().rsplit('.', 1)[-1]

    if extensao1 not in ("jpeg", "jpg", "png") or extensao2 not in ("jpeg", "jpg", "png"):
        sys.exit("Invalid Input")
    if extensao1 != extensao2:
        sys.exit("Input and output have different extensions")

    try:
        with Image.open(sys.argv[1]) as img_entrada:
            tamanho_entrada = img_entrada.size
            print(tamanho_entrada)

            with Image.open(sys.argv[2]) as img_saida:
                tamanho_saida = img_saida.size
                print(tamanho_saida)

                img_saida = img_saida.fit(img_saida,tamanho)
                #img_saida = img_saida.paste(img,)
                #img_saida.save(sys.argv[2])

            #with Image.open(sys.argv[2]) as imgS:

    except FileNotFoundError:
        sys.exit(f"Could not reader {sys.argv[1]}")
main()
