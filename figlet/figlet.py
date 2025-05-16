#Problem Set 4
import sys
from pyfiglet import Figlet

if len(sys.argv) == 0:
    figlet = Figlet()
    print(figlet)

elif len(sys.argv) == 2:
    figlet = Figlet(sys.argv[1],sys.argv[2])
    print(figlet)
