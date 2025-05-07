"""
while True:
    try:
        x = int(input("Valor de x ? "))
    except ValueError:
        print(f"O valor x não é um número inteiro.")
    else:
        break

print(f"x is {x}")
"""
"""
while True:
    try:
        x = int(input("Valor de x ? "))
        break
    except ValueError:
        print(f"O valor x não é um número inteiro.")

print(f"x is {x}")

"""
"""
def main():
    x = get_int()
    print(f"x is {x}")
def get_int():
    while True:
        try:
            x = int(input("Valor de x ? "))
        except ValueError:
            print(f"O valor x não é um número inteiro.")
        else:
            return x
main()
"""
"""
def main():
    x = get_int()
    print(f"x is {x}")
def get_int():
    while True:
        try:
            return int(input("Valor de x ? "))
        except ValueError:
            print(f"O valor x não é um número inteiro.")
main()
"""
"""
def main():
    x = get_int()
    print(f"x is {x}")
def get_int():
    while True:
        try:
            return int(input("Valor de x ? "))
        except ValueError:
            pass
main()
"""

def main():
    x = get_int("Valor de x ? ")
    print(f"x is {x}")
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
main()
