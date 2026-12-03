# wap to  Count the number of digits in a string

text = "Abc12345"

digit_count = 0

for char in text:

    if char.isdigit():

        digit_count += 1

print(f"Digits in the string: {digit_count}")