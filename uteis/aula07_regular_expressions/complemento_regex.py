#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "caio"
padrao = re.compile("[a]")

x = re.search(padrao,string)
#search - trás só a primeira vez
#findall - trás todas vezes que se repete
#fullmatch - trás ??

print(x)


# . representa qualquer caractere, menos \n, exemplo: pattern = "ca.." string="cabo" ou "caio"
# \. representa um ponto final
# [] conjunto de operações
# ^ representa início da string
# $ representa final da string
