
message = input("enter a message")

#length=len(message)
#print (length)

#for i in range(length):
#    print(i)
#    print(message[i])



#for i in range(-1, -(length+1), -1):
#    print(i)
#    print(message[i])        






#print(message[::-1])



rev_name=''
for i in range(len(message)-1, -1,-1):
   rev_name+=message[i]


print(rev_name)



input("press enter ")