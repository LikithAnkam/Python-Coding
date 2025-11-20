# str1=(input("enter string:-"))
# str2=str1[::-1]
# if str1==str2:
#     print("True")
# else:
#     print("False")

str1=input("enter sring:-")
str2=""
for i in str1:
    str2=i+str2
if str1==str2:
    print("true")
else:
    print("False")
    