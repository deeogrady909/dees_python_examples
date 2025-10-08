import random


WORDS = ["python", "jumble", "easy", "difficult", "answer", "xylophone"]

while WORDS:

    word = random.choice(WORDS)
    print("for debugging - word is ", word)


    WORDS.remove(word)

    #print(WORDS)








input("press enter to close")