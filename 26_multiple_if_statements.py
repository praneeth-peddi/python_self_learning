requested_toppings = ['mushrooms', 'extra cheese']
if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")

# using if statement in the context of the lists
toppings = ['pepper','chilli','corn']
for topping in toppings:
    if topping == 'chilli':
        print("Sorry we are out of chillies.")
    else:
        print(f"Adding {topping}")

# using if statement in multiple lists
fruits_available = ['apple','orange','banana','pineapple','mango','guava','kiwi','grapes']
requested_fruits = ['kiwi','pineapple','orange','ice_apple']
for requested_fruit in requested_fruits:
    if requested_fruit in fruits_available:
        print(f"adding {requested_fruit} in your cart")
    else:
        print(f"sorry {requested_fruit}s are not in stock")
