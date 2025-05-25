def main():
    plate = input("Plate: ").strip()

    if is_valid(plate) == True:
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    xcontador = 0
    xerro = 0
    #Verifica se os dois caracteres começa com letra
    if s[0:2].isalpha() == False:
        return False

    #Verifica a quantidade de caracteres
    if len(s) < 2 or len(s) > 6:
        return False

    if s.isalnum() == False:
        return False

    encontrou_numero = False
    letra_apos_numero = False
    contador = 0

    for letra in s:
        if letra.isdigit() == True:
            encontrou_numero = True
            contador = contador +1

        if contador == 1 and letra == "0":
            return False

        if encontrou_numero == True:
            if letra.isalpha() == True:
                letra_apos_numero = True

    if letra_apos_numero == False:
         return True
    else:
        return False

if __name__ == "__main__":
    main()
