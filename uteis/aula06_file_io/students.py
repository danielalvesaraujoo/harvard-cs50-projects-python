#Duas Colunas
with open("students.csv") as file:
    for line in file:
        #name, house = line.rstrip().split(",")
        #print(f"hello,", name, house)

        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")
