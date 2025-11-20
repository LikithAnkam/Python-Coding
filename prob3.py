#FACTORIAL NUMBERS 
# n=int(input())
# mul=1
# for i in range(1,n+1):
#     mul*=i
# print(mul)

def factorial(n):
    if n==0 or n==1:
       return 1
    else:
        result= n * factorial(n-1)
        return result
     
n=int(input("Enter the number: "))
result=factorial(n)
print("RESULT : ",result)



