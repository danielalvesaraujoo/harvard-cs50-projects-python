#Problem Set 4
import sys
from pyfiglet import Figlet

s = "Teste"

if len(sys.argv) == 1:
    #figlet = Figlet()
    #figlet.getFonts()
    #f = Figlet(font=sys.argv[1])
    f = Figlet(font='slant')
    print(f.renderText('text to render'))

elif len(sys.argv) == 3:
    figlet = Figlet()
    f = sys.argv[2]
    figlet.setFont(font=f)
    print(figlet.renderText(s))





