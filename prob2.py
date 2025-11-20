#Traingle validator
a=int(input("ENTER A VALUE: "))
b=int(input("ENTER B VALUE: "))
c=int(input("ENTER C VALUE: "))
if a+b>c and b+c>a and c+a>b:
    print("YES")
else:
    print("No")
    
