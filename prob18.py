#Sherlock and Divisor

# t=int(input())
# for _ in range(t):
#    n=int(input())
#    c=0
#    for i in range(2,n+1):
#       if n%i==0 and i%2==0:
#          c+=1
#          print("count is : ",c)


t = int(input())
for _ in range(t):
    n = int(input())
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if (n // i) != i and (n // i) % 2 == 0:
                count += 1
            if i % 2 == 0:
                count += 1
    print(count)
