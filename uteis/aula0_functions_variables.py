#name = input("Qual seu nome? ")
name = "Daniel"

#PRINT 1
print("PRINT1: Hello, ", end="")
print(name)

#PRINT 2
print("PRINT2: Hello,",name,sep=" ")

#PRINT 3
print("PRINT3: Hello, \"Friend\"")
print("PRINT3: Hello, \"",name,"\"",)

#PRINT 4
print(f"PRINT4: Hello, {name}")

name = name.strip()
