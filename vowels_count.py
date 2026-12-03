# wap to print the count of the vowels in the string enter by user

text = input("Enter the text : ")

vowels = "AEIOUaeiou"

count = 0

for i in text:

    if i in vowels:

        count +=1

print(count)