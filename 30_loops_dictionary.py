# using the for loop in the dictionary
user_0 = {
 'username': 'efermi',
 'first': 'enrico',
 'last': 'fermi',
 }

for key, value in user_0.items():
    print(f'\nKey: {key}')
    print(f'Value: {value}')

# using key() and for loop to know about all the keys in the dictionary
fav_lang = {
    'sarah':'python',
    'james':'c',
    'jose':'java',
    'michael':'php'
}

for name in fav_lang.keys():
    print(name) 

# default output of for loop in the dictionary is it gives keys
for name in fav_lang:
    print(f'\t{name}')
