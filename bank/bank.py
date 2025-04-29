saudacao = input("Digite uma saudação: ")

if saudacao.strip().lower().startswith("hello") == True:
    print("$0")
else:
    if saudacao.strip().lower().startswith("h") == True:
        print("$20")
    else:
        print("$100")
