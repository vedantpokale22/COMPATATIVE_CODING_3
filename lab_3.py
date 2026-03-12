# # # # # # # # # n1 = int(input("Enter the value of n1:"))
# # # # # # # # # n2 = int(input("Enter the value of n2:"))
# # # # # # # # # n3 = int(input("Enter the value of n3:"))

# # # # # # # # # if n1>n3:
# # # # # # # # #     print("n1 is greaater")
# # # # # # # # # else:
# # # # # # # # #     print("n3 is grater")

# # # # # # # # # else:
# # # # # # # # #     if n2>n3:
# # # # # # # # #         print("n2 is greater")
# # # # # # # # #     else:
# # # # # # # # #         print("n3 is greater") 

# # # # # # # # #WAP to accept percentage and if per
# # # # # # # # per > 90 ==> 'A'
# # # # # # # # per > 80 ==> 'B'
# # # # # # # # per > 70 and per <= 80 ==> 'C'
# # # # # # # # per < 60 ==> FAIL 

# # # # # # # # if condition:
# # # # # # # # elif condition:
# # # # # # # #     elif condition:
# # # # # # # # else:   

# # # # # # # # WAP to accept percentage and if per
# # # # # # # per = int(input("Enter percentage: "))
# # # # # # # if per > 90:
# # # # # # #     print("Grade A")
# # # # # # # elif per > 80:
# # # # # # #     print("Grade B")
# # # # # # # elif per > 70:
# # # # # # #     print("Grade C")
# # # # # # # else:
# # # # # # #     print("FAIL")
    
# # # # # # #indexing and sclicing are not possible in dictionary{key:value}
# # # # # # mydict = {"name":"Vedant", "age": 20, "city": "Pune"}
# # # # # # print(mydict["name"])
# # # # # # print(type(mydict))

# # # # # # mydict["age"] = 21
# # # # # # print(mydict)

# # # # # # mydict = {
# # # # # #     101: "Vedant",
# # # # # #     102: "Satyarth",
# # # # # #     "103": "mohit",
# # # # # #     "104": "satyarth"
# # # # # #     101:"Ashish",
# # # # # #     104:"Ashish"
    
# # # # # # }
# # # # # # print(mydict)

# # # # # for x in mydict:
# # # # #     print(x) 

# # # # for x in mydict.value():
# # # #     print(x)                                 

# # # # S="helicopter is a best platform for programming"
# # # # print(S.find("helicopter"))
# # # # print(S.find("best"))
# # # # print(S.find("platform"))

# # # S = "Python is highly used for programming"
# # # print(S.find("Python"))
# # # print(S.find("programming"))
# # # print(S.find("is"))

# # print('Subject Marks:')
# # phy = 50 
# # chem = 60
# # math = 70
# # print("physics = {} Chemestry = {} Maths = {}".format(phy,chem,math))
# # print("physics = {0} Chemestry = {1} Maths = {2}".format(phy,chem,math))
# # print("physics = {2} Chemestry = {1} Maths = {0}".format(phy,chem,math))
# # total = phy + chem + math
# # print("Total marks = {}".format(total))
# # print("Roll no=","7".zfill(4))

# print('prashantjha777'.isalnum())
# print('prashantjha777'.isalpha())
# print('prashantjha777'.isdecimal())
# print('prashantjha777'.isdigit())
# print('prashantjha777'.isidentifier())
# print('prashantjha777'.islower())
# print('prashantjha777'.isnumeric())
# print('prashantjha777'.isprintable())
# print('prashantjha777'.isspace())
# print ("Ashay N Bodhane")
# a=6
# b=6
# print (a+b)

# a=50
# b=30
# c=20
# d=10

# print((a+b)*c/d)
# print((a-b)*c/d)
# print((a*b)*c/d)
# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x !=y)
name = "Vedant"
for i in name :
    print(i)

  #count the vowels and consonents in name
name = "Vedant"
data = ['a','e','i','o','u']
vowels =0 #1
con =0 #3
for i in name :
    if i in data :
        vowels = vowels + 1
    else :
        con = con + 1
print("Vowels:", vowels)
print("Consonants:", con)