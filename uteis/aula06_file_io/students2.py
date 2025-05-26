import csv

def main():
    #dictwriter()
    leitor_dicionario()

def csvwriter():
    name = input("Qual é seu nome? ")
    home = input("Qual é sua casa? ")

    with open("students2.csv","a") as file:
        writer = csv.writer(file)
        writer.writerow([name, home])

def dictwriter():
    name = input("Qual é seu nome? ")
    home = input("Qual é sua casa? ")

    with open("students2.csv","a") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "home"])
        writer.writerow({"name": name, "home": home})

def leitor_dicionario():
    students = []
    with open("students2.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)

    for student in sorted(students, key=lambda student: student["name"]):
        print(f"{student['name']} is in {student['home']}")


main()
