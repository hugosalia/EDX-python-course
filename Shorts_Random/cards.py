import random
cards = ["jack", "queen", "king"]

def main():
    # Seeds are important so you can see bugs, because the random will follow a pattern.
    random.seed(3)
    # In the code below you always will get "jack, jack", that were choose randomly in the seed 3.


    # One card
    # print(random.choices(cards))
    # Two cards but with replacement: you can take two queens
    # print(random.choices(cards, k=2))
    # .sample just do without replacement
    # print(random.sample(cards, k=2))
    print(random.choices(cards, weights=[75, 20 ,5 ],k=2))
    # [75,20,5] - 75%, 20%, 5%

main()