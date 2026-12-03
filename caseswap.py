text = "pYTHon"

new = " "

for i in text:

    if i .isupper():

        new += i.lower()

    else:

        new += i.upper()

print(new)



# wap to get the count of uppercase letters and lowercase from the string below
# text = "ProGraMMinGLanGUAge"


text = "ProGraMMinGLanGUAge"

count_upper = 0

count_lower = 0

for i in text:

    if i.isupper():

        count_upper += 1

    
    else:

        count_lower += 1

print(f"number of upper case is {count_upper} \n number of lower case is {count_lower}")



# wap to the output 
# text =  "ProGraMMinGLanGUAge"   >>>>>> (get only small letters as string)


text = "ProGraMMinGLanGUAge" 

new = " "

for i in text:

    if i.islower():

        new += i

print(new)        






        
        

        


