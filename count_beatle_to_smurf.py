

beatles_file  = open("beatles_wiki.txt", "r")

counter = 0


for line in beatles_file:
    split_line = line.strip().split(" ")
    
    split_line_index = 0
  
    for word in split_line:
        
        if "Beatle" in word:
            
            counter += 1
            print(line)
            print(word + "\n")

              # print(split_line.index())
              # index = split_line.index()
            #print(split_line[split_line_index])
            print(split_line_index)
            
            split_line_index += 1  
        


print("Beatle is mentioned " + str(counter) + " times in this file")

beatles_file.close()

#print("There are " + str(counter) + " lines with Beatle mentioned" )

