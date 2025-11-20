# n=int(input("enter the number : "))
# if n==0:
#     print("1")
# else:
#     c=0
#     while n!=0:
#         n=n//10
#         c+=1
#     print("count is",c)

# n=int(input("enter number : "))
# length=len(str(n))
# print("length is : ",length)

#Count the numbers
# n=int(input("enter the number : "))
# def is_count(n):
#     if n==0:
#         print("count is : 0")
#     else:
#         c=0
#         while n!=0:
#             n=n//10
#             c+=1
#         print("count is : ",c)
# is_count(n)


#Reverse the nnumber 
# n=int(input("enter number : "))
# def rev_Num(n):
#     rev=0
#     while n!=0:
#         a=n%10
#         rev=rev*10+a
#         n=n//10
#     return rev
# reversed_num= str(rev_Num(n))
# print("Reversed string is : ",(reversed_num))
# print(type(reversed_num))

#palindrome number 


# def Palindrome_Num(n):
#     x=n
#     rev=0
#     while n!=0:
#         a=n%10
#         rev=rev*10+a
#         n=n//10
#     if rev==x:
#        return "yes"
#     else:
#        return "No"
# n=int(input("Enter the number : "))
# result=Palindrome_Num(n)
# print("The result is : ",result)

# n=int(input("enter number "))
# a=n
# b=n
# c=0
# rev=0
# while n!=0:
#     n=n//10
#     c+=1
# while a!=0:
#     x=a%10
#     rev=rev+pow(x,c)
#     a=a//10
# if rev==b:
#     print("AMSTRONG NUMBER ")
# else:
#     print(" NOT A AMSTRONG NUMBER ")

# def amstrong_Number(n):
#     c=0
#     rev=0
#     a=n
#     b=n
#     while n!=0:
#         n=n//10
#         c+=1
#     while a!=0:
#         x=a%10
#         rev=rev+pow(x,c)
#         a=a//10
#     if rev==b:
#         return "AMSTRONG"
#     else:
#         return "NOT A AMSTRONG "

# n=int(input("Enter number : "))    
# result=amstrong_Number(n)
# print("RESULT IS : ",result)

# from math import sqrt
# n=int(input("Enter the number : "))
# list=[]
# for i in range(1, int(sqrt(n))+1):
#     if n%i==0:
#         list.append(i)
#         if n//i!=i:
#             list.append(n//i)

# print(sorted(list))
           
# from math import sqrt
# n=int(input())
# list=[]
# def divisor(n):
#     for i in range(1,int(sqrt(n))+1):
#         if n%i==0:
#             list.append(i)
#             if (n//i)!=i:
#                 list.append(n//i)
#     return sorted(list)
# result=divisor(n)
# print(result)

#prime number
# n=int(input())
# c=0
# for i in range(1,n+1):
#     if n%i==0:
#         c+=1
# if c==2:
#     print("Prime ")
# else:
#     print("Not a Prime")


# from math import sqrt
# n=int(input())
# def is_Prime(n):
#     c=0
#     for i in range(1,int(sqrt(n))+1):
#         if n%i==0:
#             c+=1
#         if (n//2)!=i:
#             c+=1
#     return "true" if c==2 else "false"

# result=is_Prime(n)
# print(result)










