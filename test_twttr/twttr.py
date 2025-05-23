#Código Enviado
def main():
    texto = input("Input: ")
    texto_saida = shorten(texto)
    print("Output:" + texto_saida)


def shorten(word):
    texto_saida=''
    for letra in word:
        if letra.lower() not in 'aeiou':
            texto_saida = texto_saida + letra
    return texto_saida



if __name__ == "__main__":
    main()

