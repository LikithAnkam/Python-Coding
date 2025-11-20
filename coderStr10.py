# string=input()
# string1=list(string)

# start=0
# end=len(string1)-1
# temp=""
# while start<end:
#     temp=string1[start]
#     string1[start]=string1[end]
#     string1[end]=temp
#     start+=1
#     end-=1

# string2=''.join(string1)

# print("Reverse string : ",string2)

# string=input()
# string2=string[::-1]
# print(string2)

# num=int(input())
# num.reverse()
# print(num)

string=input()
string2=""
for s in string:
    
    string2=s+string2
print(string2)

