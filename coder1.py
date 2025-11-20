# def sum_num():
#     n=[int(x) for x in input()]
#     sum=0
#     for i in n:
#         sum+=i
#     return sum
# result=sum_num()
# print(result)
                      #QUESTION -1
# def sum_num():
#     n=int(input())
#     sum=0
#     while n>0:
#         a=n%10
#         sum+=a
#         n=n//10
#     return sum 
# result=sum_num()
# print(result)

# def sum_num():
#     str=input()
#     sum=0
#     for i in str:
#         sum+=int(i)
#     return sum
# result=sum_num()
# print(result)
  
                            #   QUESTION -2

# def reverse_num():
#     num=(input("enter the string :"))
#     rev=num[::-1]
#     return rev
# result=reverse_num()
# print(result)

# def reverse_num():
#     n=int(input())
#     rev=0
#     while n>0:
#         a=n%10
#         rev=rev*10+a
#         n=n//10
#     return rev

# result=reverse_num()
# print(result)

# def reverse_num():
#     num=input()
#     new_num=""
#     for i in num:
#         new_num=i+new_num
#     return new_num
# result=reverse_num()
# print(result)

# def reverse_num():
#     num=input()
#     new_num=''.join(reversed(num))
#     return new_num
# result=reverse_num()
# print(result)
#                                                                #QUESTION-3
# def factorial():
#     num=int(input())
#     mul=1
#     while num>0:
#         mul=mul*num
#         num=num-1
#     return mul
# result=factorial()
# print(result)

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         fact=n*factorial(n-1)
#     return fact
# n=int(input())
# result=factorial(n)
# print(result) 

                                                         #    QUESTION-4
# def middle():
#     string=input()
#     length=len(string)
#     if length%2==0:
#         print(string[(length//2)-1],string[length//2],end="")
#     else:
#         print(string[length//2],end="")
# middle()



                                                             #Question-5

# num=int(input())
# sum=0
# string=str(num)
# length=len(string)
# add=int(string[0])+int(string[length-1])
# while num>0:
#     a=num%10
#     sum=sum+a
#     num=num//10
# if add==sum-add:
#     print("Equal")
# else:
#     print("Not Equal")

def sum_ofdigit():
    num=int(input())
    sum=0
    string=str(num)
    length=len(string)
    add=int(string[0])+int(string[length-1])
    while num>0:
        a=num%10
        sum+=a
        num=num//10
    if add==sum-add:
        return "Equal"
    else:
        return "Not Equal"
    
result=sum_ofdigit()
print(result)

