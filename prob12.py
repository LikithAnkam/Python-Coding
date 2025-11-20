#AMSTRONG NUMBER
# n=int(input())
# a=n
# x=n
# c=0
# sum=0
# while n>0:
#     n=n//10
#     c+=1
# while a>0:
#     b=a%10
#     sum=sum+b**c
#     a=a//10

# if x==sum:
#     print(" YES ")
# else:
#     print(" NO ")

# n=int(input("Enter the number: "))
# order=len(str(n))
# sum=0
# temp=n
# while temp>0:
#     a=temp%10
#     sum+=a**order
#     temp=temp//10

# if n==sum:
#     print("AMSTRONG NUMBER ")
# else:
#     print("NOT AN AMSTRONG NUMBER ")  

import math
n=int(input("Enter the number: "))
order=len(str(n))
sum=0
temp=n
while temp>0:
    a=temp%10
    sum+=pow(a,order)
    temp=temp//10
if n==sum:
    print("AMSTRONG NUMBER:-")
else:
    print("NOT AN AMSTRONG NUMBER:-")  








    



