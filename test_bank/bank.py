def main():
    saudacao = input("Digite uma saudação: ")
    valor = int(value(saudacao))
    print(valor)

def value(greeting):
    saudacao = greeting
    if saudacao.strip().lower().startswith("hello") == True:
        return 0
    else:
        if saudacao.strip().lower().startswith("h") == True:
            return 20
        else:
            return 100

if __name__ == "__main__":
    main()


