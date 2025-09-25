rivers = ['krinna','godavari','kaveri','ganga','narmada']
'''
methods used in this file
1.sort()
2.sorted()
3.reverse()
4.len()
'''
rivers.sort() # sorts in alphabetical order
print(rivers)

rivers.sort(reverse=True) # sorts in reverse order
print(rivers)

print(sorted(rivers)) # prints sorted list without changing real list
print(sorted(rivers,reverse=True))

fruits = ['apple','banana','orange']
fruits.reverse() 
# this method doesnt work directly inside the print function because ,
# it reverses the original list and has no value to print after doing that,
#same applies for sort method 
print(fruits)

# finding the length of the list
length = len(fruits)
print(length)
print(len(rivers))
