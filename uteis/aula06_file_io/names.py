"""names = []
for _ in range(3):
    names.append(input("What's your name? "))

for name in sorted(names):
    print(f"hello, {name}")
"""
# w - Recria o arquivo
# a - abre e anexa ao arquivo


def main():
    ler()

def escrever():
    name = input("What's your name? ")
    with open("names.txt", "a") as file:
        file.write(f"{name}\n")

    #file.close()

def ler():
    with open("names.txt", "r") as file:
        for line in lines:
            print("hello,",line.rstrip())

"""        lines = file.readlines()
    for line in lines:
        print("hello,",line.rstrip())
"""

main()
