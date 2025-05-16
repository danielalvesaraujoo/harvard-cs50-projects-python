#Problem Set 4
import sys
from pyfiglet import Figlet

s = "Teste"
figlet = Figlet()
#figlet.getFonts()
#f = Figlet(font=sys.argv[1])
figlet.setFont(font=sys.argv[1])
print(figlet.renderText(s))
"""

#f = Figlet(font='slant')
#print(f.renderText('text to render'))

"""
if len(sys.argv) == 0:
    figlet = Figlet()
    print(figlet)

elif len(sys.argv) == 2:
    figlet = Figlet(sys.argv[1],sys.argv[2])
    print(figlet)
"""

