#from random import choice
#import random

#Cara ou Coroa
#coin = random.choice(["heads","tails"])
#print(coin)

#Numero Aleatório
#number = random.randint(1, 10)
#print(number)

#Embaralhar
#cards = ["Valete","Rainha","Rei"]
#random.shuffle(cards)
#for card in cards:
#    print(card)

#Média
#import statistics
#print(statistics.mean([100,90]))

#Comando ao chamar arquivo.py, exemplo: python aula04.py Daniel
import sys

if len(sys.argv) < 2:
    print("Too few argumentes")
elif len(sys.argv) >2:
    print("Too many argumentes")
else:
    print("hello, my name is", sys.argv[1])

