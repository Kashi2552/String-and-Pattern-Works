text = input("Enter the text : ")

text.lower()

new = ""

vowels = "aeiou"

for i in text:

    if i in vowels:

        new += i

print(new)