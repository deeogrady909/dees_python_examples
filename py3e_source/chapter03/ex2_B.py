import random

heads = 0
tails = 0
i = 0
#for i in range(100):
while i < 100:
    the_number = random.randint(0, 1)

    print(i)

    if the_number == 0:
        heads += 1
    else:
        tails += 1
    i += 1
        
print(" heads wins " , heads, " times")
print("tails wins ", tails, " times")

input("press enter to close")
