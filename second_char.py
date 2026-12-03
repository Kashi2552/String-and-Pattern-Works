# Print every second character from the string


text = "pythontp"

new = ""

for i in range(len(text)):         #range(8) 0,1,2,3,4,5,6,7

    if i % 2 != 0:

        new += text[i]

print(new)