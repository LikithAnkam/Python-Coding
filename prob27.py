#Modulo range sum of numbers
n=int(input())
m=int(input())
sum1=0
mod=10**9+7

for i in range(n,m+1):
    sum1+=i
    sum1=sum1%mod
    
print(sum1)
