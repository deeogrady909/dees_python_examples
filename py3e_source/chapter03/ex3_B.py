# Guess My Number
#
# The computer picks a random number between 1 and 100
# The player tries to guess it and the computer lets
# the player know if the guess is too high, too low
# or right on the money

import random  

print("\tWelcome to 'Guess My Number'!")
print("\nI'm thinking of a number between 1 and 100.")
print("Try to guess it in as few attempts as possible.\n")

# set the initial values
the_number = random.randint(1, 100)
#just for debugging
print("for debugging, the number is ", the_number)

guess = int(input("Take a guess: "))
tries = 1
win = False

# guessing loop

for i in range(1):
    if guess > the_number:
        print("Lower...")
    elif guess < the_number:
        print("Higher...")
    else:
        print("Correct")
        win = True
        break
    guess = int(input("Take a guess: "))
    tries += 1
    

#print("run out of guesses")

if win:       
    print("You guessed it!  The number was", the_number)
    print("And it only took you", tries, "tries!\n")
else:
    print("stupid fucker " )
  
input("\n\nPress the enter key to exit.")
