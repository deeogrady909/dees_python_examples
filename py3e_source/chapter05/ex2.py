attributes={"strength":0, "health":0}
atts_total = 30


#print(attributes["strength"])


for key in attributes:
    value=input("what value do you want for: " + key + " you have " + atts_total + "points left ")
    total -= value
    
    attributes[key] = value


print(attributes)

input("press enter to close")