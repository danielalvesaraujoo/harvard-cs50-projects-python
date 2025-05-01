#----AULA 1 - CONDITIONALS--------
"""
x = int(input("Valor de x? "))
y = int(input("Valor de y? "))

if x < y:
    print("x é menor que y")
elif x > y:
    print("x é maior que y")
else:
    print("x é igual a y")

"""


name = input("What's yout name? ")
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
