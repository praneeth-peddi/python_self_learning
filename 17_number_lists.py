# range function helps in python with the numbers

for numbers in range(5): # print from 0 to n-1
    print(numbers)

for numbers in range(1,7):
    print(numbers) # prints fin the given range 1 to n-1

for numbers in range(0,11,2):
    print(numbers) # it skips every number by 2

# making a number list using range function
numbers = list(range(1,6))
print(numbers)

numbers = list(range(6))
print(numbers)

# print even number list
even_numbers = list(range(0,11,2))
print(even_numbers)

# print odd numbers
odd_numbers = list(range(1,10,2))
print(odd_numbers)

# list of square of first 10 squares 
squares = [] # iniating an empty list
for number in range(1,11):
    square = number*number
    squares.append(square)
print(squares)  

# min,max and sum functions
numbers = [1,2,34,56,65,99]
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# list comprehension
squares = [value**2 for value in range(1,11)]
print(squares)