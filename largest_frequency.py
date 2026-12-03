# wap to get the having the largest freequency from the string

text = "programmming"

largest = 0

element = ""

for i in text:

    if text.count(i) > largest:

        largest = text.count(i)

        element = i 

print(f"{element} has the largest frequency of {largest}")

