# a simple if statement consists of a single condition
age = 19
if age >= 18:
    print("congrats u can cast ur vote")

# if-else statement
if age >= 18:
    print("Congrats you can vote")
else:
    print("Sorry u cannot vote!")

# if-elif-else chain
age_of_person = 12

if age_of_person <= 5:
    print("Entry id free.")
elif age_of_person > 5 and age_of_person <= 15:
    print("Entry ticket price is 125 Rupees")
else:
    print("Entry ticket price is 250 Rupees")

# better way of writing if-elif-else block

if age_of_person <= 5:
    price = "Free Entry"
elif age_of_person > 5 and age_of_person <= 15:
    price = "125 Rupees"
else:
    price = "250 Rupees"
print(price)

# even better way
if age < 4:
    price = 0
elif age < 18:
    price = 25
else:
    price = 40
print(f"Your admission cost is ${price}.")

# u can use any number od elif blocks as u like there is no restriction
# also if-elif chain works even without the else block
if age < 4:
 price = 0
elif age < 18:
 price = 25
elif age < 65:
 price = 40
elif age >= 65:
 price = 2
print(f"Your admission cost is ${price}.")