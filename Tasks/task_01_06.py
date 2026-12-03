# wap to Count the number of uppercase and lowercase letters in a string

text = "PyTHon123"

uppercase_count = 0

lowercase_count = 0

for char in text:

    if char.isupper():

        uppercase_count += 1

    elif char.islower():

        lowercase_count += 1

print(f"Uppercase letters: {uppercase_count} and Lowercase letters: {lowercase_count} ")





