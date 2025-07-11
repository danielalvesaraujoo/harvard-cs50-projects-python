"""
MEOWS = 3

for _ in range(MEOWS):
    print("meow")
"""
"""
class Cat:
    MEOWS = 3

    def meow(self):
        for _ in range(Cat.MEOWS):
            print("meow")

cat = Cat()
cat.meow()
"""
"""
def meow(n: int):
    for _ in range(n):
        print("meow")

number: int = int(input("Number: "))
meow(number)

"""

import argparse

parser = argparse.ArgumentParser(description="Meow like a cat")
parser.add_argument("-n", default=1,  help="number of times to meow", type=int)
args = parser.parse_args()

for _ in range(args.n):
    print("meow")



