#DIVISOR COUNTING
t=int(input())
while t!=0:
    n=int(input())
    c=0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    print("divisors are: ",c)
    t-=1
    