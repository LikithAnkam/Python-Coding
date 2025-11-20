# Write a program to convert all the upper case letters in the given string to  lower case letter and vice versa.  
# Testcase1 : JohnWick  
# Output : jOHNwICK  
# Explanation : All the upper case letters changed to lower case and vise  versa.  



string=input()
new_string=""
for ch in string:
    if ch.isupper():
        new_string+=ch.lower()
    elif ch.islower():
        new_string+=ch.upper()
    else:
        new_string+=ch
print("converted string:",new_string)

