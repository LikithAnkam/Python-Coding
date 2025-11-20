# num=[10,20,50,30,25]
#FIND MAX NUMBER 
# n=int(input("enter number:-"))
# num=[int(x) for x in input("enter num into array:-").split()][:n]

# max=num[0]
# for i in range(0,len(num)):
#     print(num[i])
#     if num[i]>max:
#         max=num[i]

# print("Max number is :",max)

#USING FUNCTION 
def Max_num():
    n=int(input())
    num=[int(x) for x in input().split()][:n]
    max=num[0]
    for i in range(0,len(num)):
        if num[i]>max:
            max=num[i]
    print("Max number is:",max)
Max_num()

def Max_num():
    n=int(input())
    num=[int(x) for x in input().split()][:n]
    max=num[0]
    for i in range(0,len(num)):
        if num[i]>max:
            max=num[i]
    return max
result=Max_num()
print(result)