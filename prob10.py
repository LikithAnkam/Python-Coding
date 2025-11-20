#K missing number
n=int(input())
newl=[(int(item)) for item in input().split(",")]
sum=0
a=int((n*(n+1))/2)
for i in newl:
    sum+=i
print(a-sum)





 
