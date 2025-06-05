"""
#TUPLES
def main():
    student = get_student()
    if student[1] == "Padma":
        student[1] = "Ravenclaw"
    print(f"{student[0]} from {student[1]}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return [name, house]

if __name__ == "__main__":
    main()

"""
"""
#DICIONÁRIO
def main():
    student = get_student()
    if student["name"] == "Padma":
        student["house"] = "Ravenclaw"
    print(f"{student['name']} from {student['house']}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return {"name" : name, "house": house}

if __name__ == "__main__":
    main()
"""


#CLASSES
class Student:
    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor","Hufflepuff","Ravenclaw","Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
        
def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    student.name = input("Name: ")
    student.house = input("House: ")
    student = Student(name, house)
    return student


if __name__ == "__main__":
    main()

#39:40 minutos do video
