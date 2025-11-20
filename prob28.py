#binary number 
# t=int(input())
# for _ in range(t):
#     n=int(input())
#     div=0
#     while n!=0:
#         a=n%2
#         div=div*10+a
#         n=n//2

# print("binary number : ",div)

t=int(input())
for _ in range(t):
    n=int(input())
    binary=""
    if n==0:
        binary="0"
    while n!=0:
        a=n%2
        binary=str(a)+binary
        n=n//2
          
    print(binary)

