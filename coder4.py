# Write a program to print the string after removing the duplicate characters  in the string.  
# Testcase1 : madam  
# Output : d  
# Explanation : In the given string madam, the duplicates are m,a. After  removing m’s and a’s from the given string we formed a new string d.  



# string=input("enter string:")
# length=len(string)
# new_string=""
# for i in range(0,length):
#     count=0
#     for j in range(0,length):
#         if string[i]==string[j]:
#             count+=1
#     if count==1:
#         new_string=new_string+string[i]
# print("dupicate characters is :",new_string)

string=input()
dict={}
for ch in string:
    if ch in dict:
        dict[ch]+=1
    else:
        dict[ch]=1

new_string=""
for ch in string:
    if dict[ch]==1:
        new_string+=ch
print(new_string)


