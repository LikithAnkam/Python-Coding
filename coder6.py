# Write a program to print all the Upper case letters in the string in reverse  order and then followed by the lower case letters .  
# Testcase1 : NumberOne  
# Output : ONumberne  
# Explanation : In the given string NumberOne, Uppercase letters are N,O.  The reverse order of them are ON next it is followed by lowe case letters  (umberne). So final string is ONumberne



str1=input("enter string:-")
str2=""
for ch in str1:
    if ch.isupper():
        str2=ch+str2
for ch in str1:
    if ch.islower():
        str2=str2+ch
print("new string is:-",str2)


