'''
1.A list is a collection of items in a particular order.
3.items inside the list are called elements
2.In Python, square brackets ([]) indicate a list, and individual elements
  in the list are separated by commas.
'''
fruits = ['apple','banana','orange']
print(fruits)

numbers = [1,2,3,4,5]
print(numbers)

list_of_items = [1,'name',5.0]   # u can put any kind of data inside a list
print(list_of_items)

# acessing individual elements inside a list

print(numbers[0]) # prints number 1
print(fruits[2]) # prints orange

print(fruits[1].upper())

# indexing in python starts from 0 and not from 1

# !!! there is a speacial type of indexing in python called neagtive indexing

print(fruits[-1]) # prints last element of the lists
print(fruits[-2])

# print(fruits[-4]) throws a listnindex out of range error message

message = f"{fruits[0]} {fruits[2]}"
message2 = f"{fruits[0]},{fruits[2]}"
print(message)
print(message2)

