def main():
    saldo_devedor=50
    print(f"Amount Due: {saldo_devedor}")

    while saldo_devedor > 0:
        dinheiro = int(input("Insert Coin: "))
        if dinheiro == 25 or dinheiro == 10 or dinheiro == 5:
            saldo_devedor = saldo_devedor - dinheiro
        if saldo_devedor > 0:
            print(f"Amount Due: {saldo_devedor}")

    if saldo_devedor < 0:
        saldo_devedor = saldo_devedor*(-1)

    print(f"Change Owed: {saldo_devedor}")

main()



