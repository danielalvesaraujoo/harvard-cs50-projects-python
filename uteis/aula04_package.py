import cowsay
import sys
bichos = ['beavis', 'cheese', 'cow', 'daemon', 'dragon', 'fox', 'ghostbusters', 'kitty',
'meow', 'miki', 'milk', 'octopus', 'pig', 'stegosaurus', 'stimpy', 'trex',
'turkey', 'turtle', 'tux']
if len(sys.argv) == 2:
    #cowsay.cow("Hello, " + sys.argv[1])
    for bicho in bichos:
        if hasattr(cowsay, bicho):
            funcao = getattr(cowsay, bicho)
            funcao("Hello, " + sys.argv[1])
        


