"""names = []
for _ in range(3):
    names.append(input("What's your name? "))

for name in sorted(names):
    print(f"hello, {name}")
"""
# w - Recria o arquivo
# a - abre e anexa ao arquivo


def main():
    #ordenar()
    #ordenar_simples()
    ordenar_decrescente()

def escrever():
    name = input("What's your name? ")
    with open("names.txt", "a") as file:
        file.write(f"{name}\n")

    #file.close()

def ler():
    with open("names.txt", "r") as file:
        for line in file:
            print("hello,",line.rstrip())

"""        lines = file.readlines()
    for line in lines:
        print("hello,",line.rstrip())
"""

def ordenar():
    names = []
    with open("names.txt") as file:
        for line in file:
            names.append(line.rstrip())

    for name in sorted(names):
        print(f"hello, {name}")

def ordenar_simples():
    with open("names.txt") as file:
        for line in sorted(file):
            print(f"hello,", line.rstrip())

def ordenar_decrescente():
    names = []
    with open("names.txt") as file:
        for line in file:
            names.append(line.rstrip())

    for name in sorted(names, reverse=True):
        print(f"hello, {name}")

main()
