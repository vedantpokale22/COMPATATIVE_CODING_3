# # # # # # mylist = ["Jai", "Shree", "Ram", "Hare", "Krishna", "11", "10,1", "Vedant"]
# # # # # # # print(mylist)
# # # # # # # print(mylist[0])
# # # # # # # print(mylist[1])            
# # # # # # # print(mylist[2])
# # # # # # # print(mylist[3])
# # # # # # # print(mylist[-1])
# # # # # # # # original code used a float index which caused a TypeError
# # # # # # # print(mylist[2])
# # # # # # # print(mylist[:5])
# # # # # # # print(mylist[1:])
# # # # # # # print(mylist[1:5:2])
# # # # # # # print(mylist[:])
# # # # # # # print(mylist[::-1])

# # # # # # # mylist.append("Shivaji")
# # # # # # # mylist.insert(0, "Rama")
# # # # # # # print(mylist)

# # # # # # # mylist.insert(3, "Sita")
# # # # # # # print(mylist)

# # # # # # mylist.remove("11")
# # # # # # print(mylist)

# # # # # # mylist=[['rama', 'sita'], ['jai', 'shree'], ['krishna', 'hare']]
# # # # # # print("example of multi-dimensional list:", mylist)
# # # # # # print(mylist)
# # # # # # print(mylist[0][0])
# # # # # # # print(mylist[0][1])
# # # # # # # print(mylist[1][0])
# # # # # # # # print(mylist[1][1])
# # # # # # # print(mylist[2][0])
# # # # # # # print(mylist[2][1])

# # # # # # # # -----------------------------------------------------------------------------------------------------------

# # # # # # list = ['Hare', 'Krishna'] 
# # # # # # print(list)

# # # # # # list1 =[1,2,3,4,'KRISHNA']
# # # # # # print(list1*2)
# # # # # # print(list1*3)
# # # # # # print(list1)

# # # # # # list2=[50,25.50,'prashant']
# # # # # # list2.clear()
# # # # # # print(list2)

# # # # # name="Vedant"       
# # # # # print(name)
# # # # # myname=list(name)
# # # # # print(myname)   

# # # # # sorting example
# # # # # name="Vedant"       
# # # # # print(name)
# # # # # myname=list(name)
# # # # # print(myname)   

# # # # # # sorting example
# # # # # mylist = [5, 2, 9, 1, 5, 6]
# # # # # mylist.sort()
# # # # # print(mylist)

# # # # math = 10
# # # # phy = 50
# # # # print(id(math))
# # # # print(id(phy))

# # # # Alaising
# # # # mylist = [1, 2, 3, 4, 5]
# # # # newlist = mylist
# # # # print(id(mylist))
# # # # print(id(newlist))

# # # #Looping through list

# # # # two types of expression useed in opeartor
# # # # 1] Membership operator
# # # # 2] Not in operator

# # # # name = "Vedant"
# # # # print("V" in name)
# # # # print("v" in name)

# # # # for i in range(2,10,2):
# # # #     print(i)

# # # for i in range(1,11):
# # #     print(i*2)
# # # for i in range(1,11):
# # #     print(i*3)
# # # for i in range(1,11):    
# # #     print(i*4)
# # # for i in range(1,11):    
# # #     print(i*5)
# # # for i in range(1,11):
# # #     print(i*6)
# # # for i in range(1,11):
# # #     print(i*7)

# # # for i in range(1,11):
# # #     print(i," ")

# # # for i in range(1,11):
# # #     print(i*8)
# # # for i in range(1,11):
# # #     print(i*9)
# # # for i in range(1,11):    
# # #     print(i*10)
# # # for i in range(1,11):    
# # #     print(i*11)
# # # for i in range(1,11):
# # #     print(i*12)
# # # for i in range(1,11):
# # #     print(i*13)

# # # WAP to acceptmany digit and check that 
# # # no = int(input("Enter a digit: "))
# # # if no>0:
# # #     print("The number is positive")
# # # elif no<0:
# # #     print("The number is negative")

# # #     if no == 0:
# # #         print("The number is zero")

# # #WAP to accpt days and Check working days and wekkend
# # day = input("Enter a day: ")
# # if day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]:
# #     print("It is a working day")    
# # else:
# #     print("It is a weekend day")

# #WAP to accept three paper marks and cakaculate total, percentage and if percentage is greater then equal to 60 then he is eligible for the placement

# marks1 = int(input("Enter marks of paper 1: "))
# marks2 = int(input("Enter marks of paper 2: ")) 
# marks3 = int(input("Enter marks of paper 3: "))
# total = marks1 + marks2 + marks3
# percentage = (total/300)*100
# print("Total marks: ", total)
# print("Percentage: ", percentage)
# if percentage >= 60:
#     print("Congratulations! You are eligible for the placement.")
# else:
#     print("Sorry, you are not eligible for the placement.")
    
#WAP TO AACEPT five diffrent var and check max value print by using simple if statement  
var1 = int(input("Enter first value: "))
var2 = int(input("Enter second value: "))
var3 = int(input("Enter third value: "))
var4 = int(input("Enter fourth value: "))
var5 = int(input("Enter fifth value: "))
max_value = var1
if var2 > max_value:
    max_value = var2    
if var3 > max_value:
    max_value = var3
if var4 > max_value:
    max_value = var4
if var5 > max_value:
    max_value = var5

print("The maximum value is: ", max_value)  

