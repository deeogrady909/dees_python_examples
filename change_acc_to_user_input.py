
beatles_file  = open("beatles_wiki.txt", "r")

altered_file = open("altered.txt", "w")

input_old = ""
input_new = ""

old_list = []

old_to_new_dict = {}


#while input_old != "q":
while True:
    input_old = input("Please enter the word you would like to replace - or press q to quit ")
    if input_old == "q":
        break
    
    old_word=input_old.strip()
    old_list.append(old_word)


for old_word in old_list:
    input_new = input("Please enter the word you would like to replace " + old_word + " with ")
    new_word=input_new.strip()
    old_to_new_dict.update({old_word: new_word})
    
print(old_to_new_dict)

print("Going to replace the words as requested....")

for line in beatles_file:
    split_line = line.strip().split(" ")
    
    split_line_index = 0
  
    for word in split_line:
        for key, value  in old_to_new_dict.items():
            if key == word:
                #print(split_line)
                # replace the word found with new value
                split_line[split_line_index] = value
                
                print(split_line)
                
        split_line_index += 1
    
    my_string = " ".join(element for element in split_line)
    
    altered_file.write(str(my_string) + "\n")

beatles_file.close()

# TO DO - CHANGE Beatles and Beatlemania to Smurfs and Smurfmania by just replacing Beatle (with Smurf)



