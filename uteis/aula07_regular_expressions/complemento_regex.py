#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "Olá meu nome é caio caio"
padrao = re.compile("caio")

x = re.findall(padrao,string)
#search - trás só a primeira vez
#findall - trás todas vezes que se repete
#fullmatch - trás ??

print(x)


# . representa qualquer caractere menos \n
