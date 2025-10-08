
beatles_file  = open("beatles_wiki.txt", "r")

smurf_file = open("smurf.txt", "w")

for line in beatles_file:
    split_line = line.strip().split(" ")
    
    split_line_index = 0
  
    for word in split_line:
        if "Beatles" in word:
            #print(split_line_index)
            split_line[split_line_index] = "Smurfs"
        split_line_index += 1
    
    my_string = " ".join(element for element in split_line)
    
    smurf_file.write(str(my_string) + "\n")

beatles_file.close()