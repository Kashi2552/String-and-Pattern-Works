
for i in range (1,6):

    print("i")

"""
    1
    2
    3
    4
    5

 """   

for i in range(1,6):

    print("*",end="")

"""

 *****

"""



for j in range(1,6):

    for i in range(1,6):

        print(i,end=" ")

    print()

"""

1 2 3 4 5 
1 2 3 4 5 
1 2 3 4 5 
1 2 3 4 5 

"""

for j in range(1,4):

    for i in range (1,6):

        print("*",end="")

    print()

"""

*****
*****
*****

"""

for i in range(1,6):

    for j in  range(5):

        print(i,end="")
    
    print()
    
"""

11111
22222
33333
44444
55555

"""


for i in range(5,0,-1):

    for j in range(5):

        print(i,end="")

    print()

"""

55555
44444
33333
22222
11111

"""

for i in range(1,6):            # i = 1 , 2 , 3 , 4 , 5

    for j in range(1,i+1):      

        print(j,end=" ")

    print()

"""

1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 


"""

for i in range(1,6):

    for j in range(1,6-i+1):

        print(i,end=" ")
    
    print()

"""
1 1 1 1 1 
2 2 2 2 
3 3 3 
4 4 
5 

"""