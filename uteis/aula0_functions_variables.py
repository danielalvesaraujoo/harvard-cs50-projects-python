#------------VARIÁVEIS STRING-----------
"""
#name = input("Qual seu nome? ")
name = "Daniel"

#PRINT 1
print("PRINT1: Hello, ", end="")
print(name)

#PRINT 2
print("PRINT2: Hello,",name,sep=" ")

#PRINT 3
print("PRINT3: Hello, \"Friend\"")
print("PRINT3: Hello, \""+name+"\"")

#PRINT 4
print(f"PRINT4: Hello, {name}")

#FUNÇOES#
name = input("Qual seu nome? ").strip().capitalize().title()

#Remove Espaços da String
name = name.strip()

#Coloca a primeira letra em Maiúsculo
name = name.capitalize()

#Coloca a primeira letra de todas palavras Maiúsculo
name = name.title()

#PRINT 5
print(f"PRINT5: Hello, {name}")
"""


#----VARIÁVEIS INT------
"""
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))
print(x+y)
"""

#----VARIÁVEIS FLOAT------
"""
x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))
z = round(x+y)
print(f"{z:,}") #Arredonda (inteiro)


x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))
#z = round(x / y, 2) #Arredonda para duas casas decimais
z = x / y
print(f"{z:.2f}") #Arredonda para duas casas decimais
"""


#-----CRIANDO FUNÇOES----#
"""
def hello(to="World"):
    print("Hello,", to)

hello()
name = input("Qual seu nome? ")
hello(name)
"""

"""
def main():
    name = input("Qual seu nome? ")
    hello(name)

def hello(to="World"):
    print("Hello,", to)

main() #main = principal
"""

def main():
    x = int(input("Valor de X? "))
    print("x ao quadrado é", square(x))

def square(n):
    #return n*n
    #return n ** 2
    #return pow(n,2)

main() #main = principal
