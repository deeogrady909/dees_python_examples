

beatles_file  = open("beatles_wiki.txt", "r")

counter = 0


for line in beatles_file:
    split_line = line.strip().split(" ")
    
    same_line = False
    number_on_line = 0
    
    beatle_words = []
    
    
    for word in split_line:
        if "Beatle" in word:
            beatle_words.append(word)
            same_line = True 
            counter += 1

            if same_line:
                number_on_line += 1
            
    if same_line:
        print("I caught " + str(number_on_line) + " on this line...")
        print(line.strip())
        print("and the words are...")
        for beatle_word in beatle_words:
            print(beatle_word)
            
        print("That makes " + str(counter) + " in total so far" + "\n")
    
print("Beatle is mentioned " + str(counter) + " times in this file")

beatles_file.close()
