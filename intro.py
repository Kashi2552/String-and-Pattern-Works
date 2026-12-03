# STRING
# =======
# anything enclosed in " " is considered as collection of characters
# collection of characters
# order of characters will be maintained
# dupilcate characters
# index value is the positional value from each character in string
# string is iterable
# zero based index positions (position value start from 0)
# 
# index 0123456

text = "python"

print("pty" in text)

print("z" not in text)


# MEMBERSHIP OPERATORS

# in
# not in

text = "Python is a programming language"

print(text[1:5])    # start (inclusive) stop (exclusive)

print(text[0:7])    # "Python"

print(text[::-1])   # "egaugnal gnimmargorp a si nohtyP"


# "hello" + "World"   # helloWorld concatenation
# #Joining two or more string values using string ("+") arithmetic operator.

# "10" + "20" = "1020"

# "hello" * 3
# print hello 3 times



# METHODS
#========

# wap to get the total count of characters in the string

text = "python"

count = 0

for i in text:

    count += 1

print(count)

print (len(text))