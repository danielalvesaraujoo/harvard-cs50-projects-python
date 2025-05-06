#CÓDIGO ENVIADO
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


#OUTROS TESTES:
"""
def main():
    saldo_devedor=50

    while saldo_devedor > 0:
        print(f"Amount Due: {saldo_devedor}")

        dinheiro = int(input("Insert Coin: "))
        if dinheiro in [25,10,5]:
            saldo_devedor -= dinheiro

    troco = abs(saldo_devedor)
    print(f"Change Owed: {troco}")

main()
"""
