#Problem Set 4
import sys
from pyfiglet import Figlet

if len(sys.argv) == 2 or len(sys.argv) > 3:
    sys.exit("Invalid usage")

if len(sys.argv) == 1:
    figlet = Figlet()
    s = input("Input: ")
    print(figlet.renderText(s))

elif len(sys.argv) == 3:
    if sys.argv[1] != '-f' and sys.argv[1] != '--font':
        sys.exit("Invalid usage")

    figlet = Figlet()
    print(figlet)
    #figlet.getFonts() --VERIFICAR SE FONTE EXISTE

    figlet.setFont(font=sys.argv[2])
    s = input("Input: ")
    #print(figlet.renderText(s))





