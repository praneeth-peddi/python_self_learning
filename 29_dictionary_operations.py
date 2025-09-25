alien_1 = {'name':'rox','size':20}

# adding new key_value pairs

alien_1['color'] = 'blue'
alien_1['texture'] = 'smooth'
print(alien_1)

# starting with an empty dictionary
alien_2 = {}
alien_2['color'] = 'orange'
alien_2['size'] = 25
print(alien_2)

# modifying the values in the dictionary
print(f"The alien is  {alien_1['color']}")
alien_1['color'] = 'yellow'
print(f"the alien color is now {alien_1['color']}")

# remove the key velue pairs
print(alien_1)
del alien_1['color']
print(alien_1) # the key value pair colour : yelloe is deleted

# to use more lines in the dictionary while typing
choices = {
    'sarah':'pyhton',
    'james':'c',
    'brock':'java'
}
print(choices)
language = choices['sarah']
print(f'james choosed {language} ')

# using get method to prevent getting erorr if the key does not exist
key_value = alien_1.get('point','There is no point value assigned')
