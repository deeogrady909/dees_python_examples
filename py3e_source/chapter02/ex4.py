

car_price=int(input("Hi - please enter the car price: "))

#calculate tax 
tax = car_price * 0.2
print("tax  = ", tax )

#calculate license fee
license = car_price * 0.05
print("license = " + str(license))

dest_charge = 10
dealer_prep = 10

# calculate full price

final_price = car_price + tax + license + dest_charge + dealer_prep

print("price including tax etc. = ", final_price)





input("press enter to continue")