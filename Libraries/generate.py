# random is a module.
import random

# Now you can just call choice more directly.
# But careful because sometimes you can have a variable that has the same name.
#from random import choice

coin = random.choice(["heads", "tails"])
#coin = choice(["heads", "tails"])

# .randint(1, 10) generate a number random between 1 and 10 including these two.
number = random.randint(1,10)

cards = ["jack", "queen", "king"]

random.shuffle(cards)

for card in cards:
    print(card)

