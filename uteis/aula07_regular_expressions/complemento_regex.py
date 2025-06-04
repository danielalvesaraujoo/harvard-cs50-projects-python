#https://www.youtube.com/watch?v=l712xxSWSi4

import re

string = "C A"
padrao = re.compile("[a-zA-Z0-9]+")

x = re.fullmatch(padrao,string)
#search - tráz só a primeira vez
#findall - tráz todas vezes que se repete
#fullmatch - tráz ??

print(x)


# . representa qualquer caractere, menos \n, exemplo: pattern = "ca.." string="cabo" ou "caio"
# \. representa um ponto final
# [] conjunto de operações (possibilidades), Ex: [\w\s] - tráz tudo que é alfanumérico ou vazio. Outro Exemplo: [a-zA-Z0-9]
# ^ representa início da string
# $ representa final da string
# [^] diferente de caractere, Ex: [^b], vai trazer só o que não começar com "b"

# \w is alfanum: é um alfanumérico
# \W not is alfanum: não é um alfanumérico

# \s caracter vazio
# \S caracter não vazio

# \d números de 0 a 9
# \D não é caracter de 0 a 9

# + uma ou mais vezes
# * zero ou mais vezes
# ? zero ou uma vez
# {x} x = quantidade de vezes, Ex: {5} tem que trazer cinco vezes
# {z,y} z = minimo, y = máximo, Ex: {2,5} tem que trazer no mínimo duas vezes e no máximo cinco vezes

# CPF = ^[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}$
# e-mail = ^[\w]+@{1}[\w]+\.com(\.[a-zA-Z]{2})?$

