# Find the first non-repeating character in a string
# swiss

text = "swiss"  

for i in text:

    if text.count(i) == 1:

        print(i)

        break
    