# generally some basic naming conventions are there in any programming language

''' 1.Variable names can contain only letters, numbers, and underscores.
They can start with a letter or an underscore but not with a number'''

_valid = "this is valid,"
valid_ = "this is also valid,"
valid_1 = "this is valid too."
print(_valid,valid_,valid_1)

# 1_valid this is invalid declaration

'''2. There shouldnt be any space between 2 words in a variable
   3. also avoid short forms like : name is better than n, student_name is better than stu_name'''

message_1 = "hello"
message_1 = "world"
print(message_1)

# as python interpreter reads code line by line the most recent reference will be displayed