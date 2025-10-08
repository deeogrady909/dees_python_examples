import sys


def open_file(file_name, mode):
    try:
        the_file=open(file_name, mode)
    except IOError as e:
        print("Unable to open the file", file_name, "Ending program.\n", e)
        input("\n\nPress the enter key to exit.")
        sys.exit()
    else:
        return the_file


def words_to_replace():
    old_list = []

    #while True:
    #    input_old = input("Please enter the word you would like to replace - or press q to quit ")
    #    if input_old == "q":
    #        break
    while (input_old := input("Please enter the word you would like to replace - or press q to quit ): ")) != 'q':
        old_word=input_old.strip()
        old_list.append(old_word)
    
    return old_list

def new_words(old_list):
    old_to_new_dict = {}
    
    for old_word in old_list:
        input_new = input("Please enter the word you would like to replace " + old_word + " with ")
        new_word=input_new.strip()
        old_to_new_dict.update({old_word: new_word})
    
    return old_to_new_dict

#print("Going to replace the words as requested....")

def replace_the_words(input_file, output_file, old_to_new_dict):
    for line in input_file:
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
    
        output_file.write(str(my_string) + "\n")

#beatles_file.close()

# TO DO - CHANGE Beatles and Beatlemania to Smurfs and Smurfmania by just replacing Beatle (with Smurf)
def main():
    
    input_file = "beatles_wiki.txt"
    
    output_file = "altered.txt"
    # open the beatles wiki file
    beatles_file=open_file(input_file, "r")
    
    altered_file = open_file(output_file, "w")
    
    # enter the words to be replaced
    old_list = words_to_replace()
    print(old_list)
    
    # enter the new words to replace the old
    old_to_new_dict = new_words(old_list)
    print(old_to_new_dict)
    
    # do the replacing
    replace_the_words(beatles_file, altered_file, old_to_new_dict)
    

main()  
input("\n\nPress the enter key to exit.") 
