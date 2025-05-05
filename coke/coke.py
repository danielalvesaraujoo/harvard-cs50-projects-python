def main():
    saldo=0

    while saldo < 50:
        dinheiro = input("Insira o Dinheiro: ")
        if(dinheiro == 25 or dinheiro == 10 or dinheiro == 5):
            saldo = saldo + dinheiro
            print(f"Amount Due: {saldo}")
            
    print(f"Amount Due: {saldo}")

main()



