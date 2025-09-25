# lets check some conditional statements
car = 'bmw'
print(car == 'bmw')
print(car == 'bMw')
print(car.upper() == "BMW") # similar for lower

color = 'red'
if color != 'brown':
    print("color is not red")

requested_toppings = ['mushrooms', 'onions', 'pineapple']
print('mushrooms' in requested_toppings) # prints true or false based on the existence of the element in the list

number = 14
print(number == 14)
print(number > 13)
print(number > 15)
print(number < 13)
print(number <15)
print(number <= 13)
print(number <= 14)
print(number <= 15)
print(number >= 13)
print(number >= 14)
print(number >= 15)

numbers = [1,2,6]
if 4 not in numbers: # using not operator
    print("4 is not there")