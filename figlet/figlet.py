#Problem Set 4
import sys
from pyfiglet import Figlet
import random

if len(sys.argv) == 2 or len(sys.argv) > 3:
    sys.exit("Invalid usage")

#SEM PARAMETRO - FONTE ALEATORIA
if len(sys.argv) == 1:
    figlet = Figlet()
    #teste = random.choice(figlet)
    font=choice(figlet.getFonts()))
    print(figlet)6
    s = input("Input: ")
    print(figlet.renderText(s))

#COM PARAMETRO
elif len(sys.argv) == 3:
    if sys.argv[1] != '-f' and sys.argv[1] != '--font':
        sys.exit("Invalid usage")

    fonte = sys.argv[2]
    figlet = Figlet()
    if fonte not in figlet.getFonts():
        sys.exit("Invalid usage")
    figlet.setFont(font=fonte)
    s = input("Input: ")
    print(figlet.renderText(s))





