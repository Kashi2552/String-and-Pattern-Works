# wap to  Remove all digits from a string.
# Py123thon45

text = "Py123thon45"    

new = ""

for char in text:

    if not char.isdigit():

        new += char

print(new)
