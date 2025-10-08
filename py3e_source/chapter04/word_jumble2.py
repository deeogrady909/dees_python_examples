# Word Jumble
#
# The computer picks a random word and then "jumbles" it
# The player has to guess the original word

import random

# create a sequence of words to choose from
WORDS = (("python", "a long wriggly animal"), ("jumble", "comes before sale") ,("easy", "opposite of difficult"), ("difficult", "opposite of easy"), ("answer", "something you won't get from a manager"), ("xylophone", "you hit it with sticks"))
# pick one word randomly from the sequence
rand=random.choice(WORDS)
word = rand[0]
print("word is " , word)
# create a variable to use later to see if the guess is correct
correct = word
score = 100

# create a jumbled version of the word
jumble =""
while word:
    position = random.randrange(len(word))
    jumble += word[position]
    word = word[:position] + word[(position + 1):]

# start the game
print(
"""
           Welcome to Word Jumble!
        
   Unscramble the letters to make a word.
(Press the enter key at the prompt to quit.)
"""
)
print("The jumble is:", jumble)

hint = input("would you like a hint?: y/n")
if hint == "y":
    print("hint:", rand[1])
    score -= 10               # take 10 off your score because you needed a hint

guess = input("\nYour guess: ")
while guess != correct and guess != "":
    print("Sorry, that's not it.")
    guess = input("Your guess: ")
    score -= 10
    
if guess == correct:
    print("That's it!  You guessed it!\n")
    print("your score is : " , str(score))

print("Thanks for playing.")

input("\n\nPress the enter key to exit.")
