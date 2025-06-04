#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "caio"
padrao = re.compile("caio")

x = re.fullmatch(padrao,string)

print(x)
