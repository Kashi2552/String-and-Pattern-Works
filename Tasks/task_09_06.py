# wap to Count how many times each vowel appears

text = "Education"

vowels = "aeiouAEIOU"

for vowel in vowels:

    count = text.count(vowel)

    if count > 0:

        print(f"The vowel '{vowel}' occurs {count} times in the string '{text}'")