# #Fibnocci Number
# n=int(input())
# a=1
# b=1
# for i in range(3,n+1):
#     c=a+b
#     if i==n:
#         print(c)
#     a=b
#     b=c

    
def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)

n = int(input("Enter number of terms: "))

print("Fibonacci Series:", end=" ")
for i in range(n):
    print(fib(i), end=" ")
