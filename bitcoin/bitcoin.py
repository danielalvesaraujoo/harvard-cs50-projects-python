import sys

try:
    quantidade = float(sys.argv[1])
except ValueError:
    sys.exit("Error")

print(quantidade)
