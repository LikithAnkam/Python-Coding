#LCM AND HCF 
a=int(input())
b=int(input())
x=a
y=b

while b!=0:
   a,b= b,a%b

lcm=(x*y)//a

print("LCM : ",lcm)

print("HCF : ",a)

