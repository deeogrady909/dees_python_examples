import random

# create a sequence of words to choose from
WORDS = ("python", "jumble", "easy", "difficult", "answer", "xylophone")

# pick one word randomly from the sequence
word = random.choice(WORDS)
print("for debugging - word is ", word)

num = len(word)


print("the word has " ,  num ,  " letters")


for i in range(5):
    letter = input("which letter do you want to guess?")
    if letter in word:
        print("yep that's in it")



guess = input("ok what you reckon?")

if guess == word:
    print("well done einstien")
else:
    print("stupid git")


input("press enter to close")