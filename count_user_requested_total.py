

beatles_file  = open("beatles_wiki.txt", "r")

counter = 0

search_word = input("Please enter the word you want to search for ")

if isinstance(search_word, int):
    searchword.to_str()

print("searching for " + search_word)



for line in beatles_file:
    split_line = line.strip().split(" ")
    
    same_line = False
    number_on_line = 0
    
    found_words = []
    
    
    for word in split_line:    
        if search_word.casefold() in word.casefold():
            found_words.append(word)
            same_line = True 
            counter += 1

            if same_line:
                number_on_line += 1
            
    if same_line:
        print("I caught " + str(number_on_line) + " on this line...")
        print(line.strip())
        print("and the words are...")
        for found_word in found_words:
            print(found_word)
            
        print("That makes " + str(counter) + " in total so far" + "\n")
    
print(search_word + " is mentioned " + str(counter) + " times in this file")

beatles_file.close()
