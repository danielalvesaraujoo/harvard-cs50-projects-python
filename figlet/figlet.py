#Problem Set 4
import sys
from pyfiglet import Figlet

s = "Teste"

if len(sys.argv) == 0:
    #figlet = Figlet()
    #figlet.getFonts()
    #f = Figlet(font=sys.argv[1])
    f = Figlet(font='slant')
    print(f.renderText('text to render'))

elif len(sys.argv) == 2:
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(s))





