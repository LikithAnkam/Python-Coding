#patterns 1
# n=int(input())
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("* ",end="")
        
#     print("\n")

#pattern 2
# n=int(input())
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("* ",end="")

#     print(" ")

#pattern 3
# n=int(input())
# for  i in range(1,n+1):
#     for j in range(1,i+1):
#         print(i,"",end="")
#     print(" ")

#pattern 4
# n=int(input())
# for i in range(n,-1,-1):
#     for j in range(0,i):
#         print("* ",end="")
#     print(" ")

#pattern 5
# n=int(input())
# for i in range(n,-1,-1):
#     for j in range(1,i+1):
#         print(j ,end="")
#     print(" ")

#pattern 6
# n=int(input())
# for i in range(0,n):
#     for j in range(0,n-i-1):
#         print(" ",end="")
#     for j in range(0,2*i+1):
#         print("*",end="")
#     for j in range(0,n-i-1):
#         print(" ",end="")
#     print(" ")

#pattern 7
# n=int(input())
# for i in range(0,n):
#     for j in range(0,i):
#         print(" ",end="")
#     for j in range(0,((2*n)-(2*i+1))):
#         print("*",end="")
#     for j in range(0,n):
#         print(" ",end="")
#     print(" ")

#pattern 8
# n=int(input())
# for i in range(0,n):
#     for j in range(0,n-i-1):
#         print(" ",end="")
#     for j in range(0,2*i+1):
#         print("*",end="")
#     for j in range(0,n-i-1):
#         print(" ",end="")
#     print(" ")
# for i in range(0,n):
#     for j in range(0,i):
#         print(" ",end="")
#     for j in range(0,(2*n)-(2*i+1)):
#         print("*",end="")
#     for j in range(0,i):
#         print(" ",end="")
#     print(" ")


#Pattern 10

# n=int(input())
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("*",end="")
#     print("")

# for i in range(n-2,-1,-1):
#     for j in range(0,i+1):
#         print("*",end="")
#     print("")

#pattern 11

# n=int(input())
# c=0
# for i in range(0,n):
#     for j in range(0,i+1):
#         c+=1
#         print(" ",c,end="")
#     print("")

#pattern 12

# n=int(input())
# for i in range(1,n):
#     for j in range(1,i+1):
#         print(j,end="")
#     for j in range((2*n)-(2*i+1)):
#         print(" ",end="")
#     for j in range(i,0,-1):
#         print(j,end="")
#     print("")

#pattern 13

# n=int(input())
# for i in range(1,n):
#     for j in range(1,i+1):
#         if i%2==0 and j%2!=0:
#             print("0",end="")
#         elif i%2!=0 and j%2==0:
#             print("0",end="")
#         else:
#             print("1",end="")
#     print("")

#pattern  14
# n=int(input("enter the number :"))
# c=1
# for i in range(0,n):
#     for j in range(0,i+1):
#         print(c,end=" ")
#         c+=1
#     print(" ")

# pattern 15
# n=int(input("enter the value "))
# c=65
# for i in range(0,n):
#     for j in range(0,i+1):
#        print(chr(c),end=" ")
#        c+=1
#     c=65
#     print("")

# Pattern 16

# n=int(input("Enter the value "))
# c=65
# for i in range(n,0,-1):
#     for j in range(0,i):
#         print(chr(c),end=" ")
#         c+=1
#     c=65
#     print(" ")
        
#pattern 17
# n=int(input("Enter the value"))
# c=65
# for i in range(0,n):
#     for j in range(0,i+1):
#         print(chr(c),end=" ")
#     c+=1
#     print("")

#pattern 18
# n=int(input("enter the number : "))
# c=65
# for i in range(0,n):
#    for j in range(0,n-i-1):
#       print(" ",end="")
#    c=65
#    breakpoint=((2*i)+1)//2
#    for j in range(0,2*i+1):
#       print(chr(c),end="")
#       if j<breakpoint:
#          c+=1
#       else:
#          c-=1
#    print()
        
#pattern 19
# n=int(input("enter the value:-"))
# c=69
# for i in range(0,n):
#     d=c
#     for j in range(0,i+1):
#         print(chr(d),end=" ")
#         d=d+1
#     c=c-1
#     print("")
 
#pattern 20
# n=int(input("enter the number : "))
# for i in range(0,n):
#     for j in range(n,i,-1):
#         print("*",end="")
#     for j in range(0,2*i):
#         print(" ",end="")
#     for j in range(n,i,-1):
#         print("*",end="")
#     print("")
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("*",end="")
#     for j in range(0,(2*n)-(2*i+2)):
#         print(" ",end="")
#     for j in range(0,i+1):
#         print("*",end="")
#     print("")


#pattern 21
# n=int(input("enter the number "))
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("*",end="")
#     for j in range(0,(2*n)-(2*i+2)):
#         print(" ",end="")
#     for j in range(0,i+1):
#         print("*",end="")
#     print("")
# for i in range(1,n):
#     for j in range(n,i,-1):
#         print("*",end="")
#     for j in range(0,2*i+1):
#         print(" ",end="")
#     for j in range(n,i,-1):
#         print("*",end="")
#     print()

#pattern 22
# n=int(input("enter the value : "))
# for i in range(0,n):
#     for j in range(0,n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()

n=int(input("enter the nnumber : "))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)

