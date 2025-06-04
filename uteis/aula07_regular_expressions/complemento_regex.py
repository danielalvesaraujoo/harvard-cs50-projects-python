#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "0.21m2 "
padrao = re.compile("[\w\s]")

x = re.findall(padrao,string)
#search - trás só a primeira vez
#findall - trás todas vezes que se repete
#fullmatch - trás ??

print(x)


# . representa qualquer caractere, menos \n, exemplo: pattern = "ca.." string="cabo" ou "caio"
# \. representa um ponto final
# [] conjunto de operações (possibilidades), Ex: [\w\s] - trás tudo que é alfanumérico ou vazio
# ^ representa início da string
# $ representa final da string
# [^] diferente de caractere, Ex: [^b], vai trazer só o que não começar com "b"

# \w is alfanum: é um alfanumérico
# \W not is alfanum: não é um alfanumérico

# \s caracter vazio
# \S caracter não vazio

# \d números de 0 a 9
# \D não é caracter de 0 a 9
