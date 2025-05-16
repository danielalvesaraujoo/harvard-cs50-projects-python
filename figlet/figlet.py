#Problem Set 4
import sys
from pyfiglet import Figlet

s = input("Input: ")

if len(sys.argv) == 1:
    figlet = Figlet()
    print(figlet.renderText(s))

elif len(sys.argv) == 3:
    figlet = Figlet()
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(s))





