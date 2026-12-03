#wap to Find the first occurrence of a given character.
# String=programming, Character=r

text = "programming"

char = "r"

for index in range(len(text)):

    if text[index] == char:

        print(f"The first occurrence of '{char}' is at index {index}")

        break

    