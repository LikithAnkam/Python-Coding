#Trailing  zeros 
t=int(input())
for _ in range(t):
    n=int(input())
    div=5
    c=0
    while n//div>0:
        c+=n//div
        div=div*5
    print("count : ",c)


# t = int(input())
# inputs = []
# for _ in range(t):
#     n = int(input())
#     inputs.append(n)
#     for n in inputs:
#         div=5
#         c=0
#     while n//div>0:
#         c+=n//div
#         div=div*5
#     print("count : ",c)
