#Problem Set 4
import sys
from pyfiglet import Figlet
import random



figlet = Figlet()

#SEM PARAMETRO - FONTE ALEATORIA
if len(sys.argv) == 1:
    fonte=random.choice(figlet.getFonts())

#COM PARAMETRO
elif len(sys.argv) == 3:
    if sys.argv[1] != '-f' and sys.argv[1] != '--font':
        sys.exit("Invalid usage")
    fonte = sys.argv[2]

else:
    sys.exit("Invalid usage")

if fonte not in figlet.getFonts():
    sys.exit("Invalid usage")

figlet.setFont(font=fonte)
s = input("Input: ")
print(figlet.renderText(s))





