# wap to get the uniques characters from the string joined together

text = "programming"

new = " "

count = 0

for i in text:

    if text.count(i) == 1:

        new += i

print(new)


# wap to get the count of  uniques characters from the string joined together



text = "programming"

new = " "

count = 0

for i in text:

    if text.count(i) == 1:

        new += i

        count += 1

print(count)

