# t=int(input())
# while t>0:
#     n=int(input())
#     num=[int(x) for x in input().split()][:n]
#     sum=0
#     for i in range(0,len(num)):
#         sum+=num[i]
#     print("sum is:",sum)
# t-=1


def Array_sum():
        n=int(input())
        num=[int(x) for x in input().split()][:n]
        sum=0
        for i in range(0,len(num)):
            sum+=num[i]
        return sum
t=int(input())
while t>0:
    result=Array_sum()
    print(result)
    t-=1