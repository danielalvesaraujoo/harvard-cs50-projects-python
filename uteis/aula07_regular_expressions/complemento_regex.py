#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "caio marcos joao paulo"
padrao = re.compile("^[\w]")

x = re.findall(padrao,string)
#search - trás só a primeira vez
#findall - trás todas vezes que se repete
#fullmatch - trás ??

print(x)


# . representa qualquer caractere, menos \n, exemplo: pattern = "ca.." string="cabo" ou "caio"
# \. representa um ponto final
# [] conjunto de operações
# ^ representa início da string
# $ representa final da string
# [^] diferente de caractere, Ex: [^b], vai trazer só o que não começar com "b"

# \w is alfanum
# \W not is alfanum
