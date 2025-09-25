# if u want to copy a list u need to use list2 = list1[:]
his_fav_food = ['banana','pineapple','me']
my_fav_food = []

# now copying is helpful coz both like same food 
my_fav_food = his_fav_food[:] # [:] means from starting to ending

'''
if u use list1 = list2 then both list with adress the same reference value,
if u delete one element of the list then the second will show an error or tye value will 
get deleted in the second list too.
'''

print(his_fav_food)
print(my_fav_food)

del my_fav_food[2]
print(my_fav_food)
my_fav_food.append('him')
print(my_fav_food)