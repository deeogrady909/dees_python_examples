

beatles_file  = open("beatles_wiki.txt", "r")

counter = 0

for line in beatles_file:
   if "Beatle" in line:
      counter += 1
      print(line)

print("There are " + str(counter) + " lines with Beatle mentioned" )

