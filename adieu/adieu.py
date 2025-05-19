import inflect
p = inflect.engine()
nomes = []

while True:
        try:
                nome = input("Name: ")
                nomes.append(nome)
        except EOFError:
                print("Adieu, adieu, to",p.join(nomes))
                break
