numbers = [1,2,3,4,5,6,]
print(numbers)

# adding element to a list
numbers[0] = 9
print(numbers)

# adding an element to the list using append keyword
numbers.append(10)
print(numbers)

# inserting elements at the desired position using insert keyword
numbers.insert(3,'apple')
print(numbers)

# deleting elements from the list using del keyword
del numbers[5]
print(numbers)

# if u delete a element frm the list using del then u cant use it again its permanently deleted

# deleting a element using pop() method
'''
1. pop method works same as it works in stack it pops out the top most element of the stack
2. in case of lists last element corresponds to top of the stack
'''
print(numbers)
popped_element = numbers.pop()
print(popped_element)
print(numbers)

# popping elements from th edesired positions
numbers.pop(3)
print(numbers)
numbers.pop(-1)
print(numbers)

'''
1. remove method can be used if u dont know the position of the element but know the value of it
2. u can also use the removed value and work on it
'''
fruits = ['apple','banana','orange']
fruits.remove("apple")
print(fruits)

# we can also assign the value to a variable and use it to remove
removed_fruit = "banana"
fruits.remove(removed_fruit)
print(fruits)
print(f"{removed_fruit} is too expensive to buy.")
