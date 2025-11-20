#Reverse two numbers and print sum
t=int(input())
for _ in range(t):
    a=int(input())
    b=int(input())
    rev=0
    rev1=0
    sum=0
    while a!=0:
        x=a%10
        rev=rev*10+x
        a=a//10

    while b!=0:
        y=b%10
        rev1=rev1*10+y
        b=b//10



    sum=rev+rev1
    
    print("Sum of two numbers is : ",sum)

    