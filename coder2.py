#  Write a program to check whether the digits in-between the first and last  
# digit are less than first and last digit, if yes then print true, otherwise print  false.  
# Testcase1 : 1672  
# Output : false



n=int(input())
string=str(n)
length=len(string)
middle_digit=length-2

if middle_digit>2:
    print("YES")
else:
    print("NO")



# def count_ofNumber(n):
#     string=str(n)
#     length=len(string)
#     count=0
#     middle_digits=length-2
#     if middle_digits>2:
#         return True
#     else:
#         return False
    
# n=int(input())
# result=count_ofNumber(n)
# if result==True:
#     print("YES")
# else:
#     print("NO")
