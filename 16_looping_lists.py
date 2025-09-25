fruits = ['apple','banana','guava','orange','mango']
for fruit in fruits:
    print(fruit) # this is one method

for fruit in fruits[0:]:
    print(f'{fruit}\n') # u can also use indexing

    
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f'ohh i cant wait to see ur next trick {magician.title()}\n')
print("thank's for coming everyone") # python relies on indentation so no need to use curly braces for simple for loops.


