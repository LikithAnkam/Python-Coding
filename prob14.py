#Harshad number
n=int(input())
temp=n
sum=0
while n>0:
    a=n%10
    sum+=a
    n=n//10

if temp%sum==0:
    print("YES")
else:
    print("NO")


