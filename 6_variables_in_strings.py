first_name ="ada"
last_name ="lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)

'''
1.here f is called format these types of strings are called format strings
2.variables are placed inside curly braces where they are formatted into a combined string
'''
# greeting message using f-string
print(f"good morning miss, {full_name}")
print("hello miss "+full_name)  # this is called concatenation will also be discussed later

# u can use formatting inside print directly or inside message indirectly
message = f"Hello, {full_name.title()}!"
print(message)
