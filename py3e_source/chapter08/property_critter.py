# Property Critter
# Demonstrates properties

class Critter(object):
    """A virtual pet"""
    def __init__(self, name):
        print("A new critter has been born!")
        self.__name = name
        #self.name = name

    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, new_name):
        if new_name == "":
            print("A critter's name can't be the empty string.")
        else:
            self.__name = new_name
            print("Name change successful.")

    def talk(self):
        print("\nHi, I'm", self.name)    #using the name property
        #print("\nHi, I'm", self.__name)  #using the private attribute

# main
crit = Critter("Poochie")
crit.talk()

print("\nMy critter's name is:", end= " ")
print(crit.name)

print("\nAttempting to change my critter's name to Randolph...")
crit.name = "Randolph"
print("My critter's name is:", end= " ")
print(crit.name)

print("\nAttempting to change my critter's name to the empty string...") # this calls the setter
crit.name = ""
print("My critter's name is:", end= " ")
print(crit.name)

crit = Critter(" ") #this calls the constructor
print("My critter's name is:", end= " ")
print(crit.name)


input("\n\nPress the enter key to exit.")
