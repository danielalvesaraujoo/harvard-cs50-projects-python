#Problem Set 4
from pyfiglet import Figlet


if len(sys.argv) == 0:

elif len(sys.argv) == 2:
    goodbye(sys.argv[1])


f = Figlet(font='slant')

print(f.renderText('text to render'))

