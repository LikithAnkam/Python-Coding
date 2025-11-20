#Narcissistic number
import math
n=int(input("Enter the number: "))
length=len(str(n))
temp=n
sum=0
while n>0:
    a=n%10
    sum+=pow(a,length)
    n=n//10

if sum==temp:
    print("YES NARCISSISTIC NUMBER ")
else:
    print("NO NOT A NARCISSISTIC NUMBER ")

