#---- AULA LOOPS -------------
"""
i = 3
while i != 0:
    print("meow")
    i = i - 1
#---------------------------------------------
i = 0
while i < 3:
    print("meow")
    #i = i + 1
    i += 1
"""
#---------------------------------------------
"""
for i in range(6):
    print("meow")
"""
#---------------------------------------------
# o undereline significa que tem uma variável mas não importa o nome, pois será utilizada uma única vez
"""for _ in range(6):
    print("meow")"""
#---------------------------------------------
#print("meow\n"*3, end="")
#---------------------------------------------

"""while True:
    n = int(input("What's n? "))
    if n > 0:
        break
for _ in range(n):
    print("meow")
    """
#---------------------------------------------

"""
students = ["Hermione","Harry","Ron"]
#print (students[0])
for student in students:
    print(student)

"""
#---------------------------------------------
#Utilizado "len" pois o "range" deve ser usado com números e não com string
"""
students = ["Hermione","Harry","Ron"]
for i in range(len(students)):
    print(i+1, students[i])
"""
#---------------------------------------------
"""
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

for student in students:
    print(student,students[student])
"""
#print(students["Hermione"])
#print(students["Harry"])

#---------------------------------------------
students = {
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russel terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": ""},

    "name": "Harry": "Gryffindor",
    "name": "Ron": "Gryffindor",
    "name": "Draco": "Slytherin",
}
