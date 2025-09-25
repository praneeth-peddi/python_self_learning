# main difference between lists and tuples is that lists are dynamic while tuple size and values are fixed and we declare them with parenthesis
# simply lists are mutable while tuples are immutable
tup = (20,30)
print(tup)
print(tup[1])
for value in tup:
    print(value)

# tup.append(40) shows error because u cant change the size
# tup[1] = 500 also shows error for the same reason because u cant change the values inside a tuple once entered
print(tup) 

# Mainly tuples are used when there are fixed values that should not be changed throught the program


