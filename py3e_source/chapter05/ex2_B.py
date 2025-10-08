attributes={"strength":0, "health":0}
atts_total = 30
new_total = 0
loop = 0

for key in attributes:
    if loop > 0:
        total_str = new_total
    else:
        total_str = atts_total    
    
    if total_str > 0:
        value=int(input("what value do you want for: " + key + " - you have " + str(total_str) + " points left "))
    else:
        print("you are now out of points so nothing left to add ")
        answer=input("do you want to take some points back on pool?: y/n")
        print(answer)
        if answer == 'Y':
            att=("enter the attribute you want to take from")
            amt=("enter the amount")
        elif answer == 'n':
            print("so you said no")
    
    
    new_total = atts_total - value 
    
    while new_total < 0:
        value=int(input("idiot you dont have that many points left - pick another number"))
        new_total = atts_total - value
    
    attributes[key] = value
    loop += 1


print(attributes)

input("press enter to close")