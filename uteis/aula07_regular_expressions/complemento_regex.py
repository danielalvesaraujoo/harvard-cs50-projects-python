#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "Olá meu nome é caio"
padrao = re.compile("caio")

x = re.search(padrao,string)

print(x)
