x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print ("x is less than y")
#if x > y:
elif x > y:
    print ("x is greater than y")
#if x == y:
#elif x == y:
else:
    print ("x is equal to y")

# elif é um pouco mais otimizado, por que se a primeira for verdadeira 
# então ele já para o código sem fazer mais perguntas
# else é um pouco mais rápido no código por que não exige mais uma condicionante.

