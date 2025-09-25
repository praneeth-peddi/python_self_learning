numbers = [0,1,2,3,4,5,6,7,8,9]
# slicing
print(numbers[0:3]) # slices from 0 to n-1
print(numbers[3]) # prints the element at the index value 3
print(numbers[:3]) # if u dont give any starting index it automatically starts at the 0
print(numbers[2:]) # without ending index it prints from the specified number to the end of the list
print(numbers[-3:]) # prints last 3 items in the list

# looping through the slices
for number in numbers[-3:]:
    print(number)

for number in numbers[1:5]:
    print(number)

for number in numbers[0:]:
    print(number)