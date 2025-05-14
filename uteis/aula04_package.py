import cowsay
import sys
bichos = ['beavis', 'cheese', 'cow', 'daemon', 'dragon', 'fox', 'ghostbusters', 'kitty',
'meow', 'miki', 'milk', 'octopus', 'pig', 'stegosaurus', 'stimpy', 'trex',
'turkey', 'turtle', 'tux']
if len(sys.argv) == 2:
    #cowsay.cow("Hello, " + sys.argv[1])
    for bicho in bichos:
        #print(bicho)
        teste = bicho
        cowsay.teste.("Hello, " + sys.argv[1])
