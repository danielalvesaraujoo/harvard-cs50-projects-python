import csv

def main():
    #duas_colunas()
    #ordenar()
    #ordenar_dicionario()
    #ordernar_lambda()
    #leitor_csv()
    leitor_dicionario()

def duas_colunas():
    #Duas Colunas
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",")
            print(f"{name} is in {house}")

            #row = line.rstrip().split(",")
            #print(f"{row[0]} is in {row[1]}")

def ordenar():
    students = []
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",")
            students.append(f"{name} is in {house}")

    for student in sorted(students):
        print(student)

def ordenar_dicionario():
    students = []
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",")
            student = {"name":name, "house":house}
            #student["name"] = name
            #student["house"] = house
            students.append(student)

    def get_name(student):
        return student["name"]

    def get_house(student):
        return student["house"]

    for student in sorted(students, key=get_house):
        print(f"{student['name']} is in {student['house']}")


def ordernar_lambda():
    students = []
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",")
            student = {"name":name, "house":house}
            students.append(student)

    for student in sorted(students, key=lambda student: student["name"]):
        print(f"{student['name']} is in {student['house']}")

def leitor_csv():
    students = []
    with open("students.csv") as file:
        reader = csv.reader(file)
        for name, home in reader:
            students.append({"name": name, "home": home})

    for student in sorted(students, key=lambda student: student["name"]):
        print(f"{student['name']} is in {student['home']}")


def leitor_dicionario():
    students = []
    with open("students.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({"name": row["name"], "home": row["home"]})

    for student in sorted(students, key=lambda student: student["name"]):
        print(f"{student['name']} is in {student['home']}")




main()
