
# Write a program to print the vowels in the given string in reverse order.  
# Testcase1 : Helloworld  
# Output : ooe  
# Explanation : Vowels in the given string Helloworld are e,o,o . The  reverse order of eoo is ooe. 


def vowel(word):
    length=len(word)
    vowels="AEIOUaeiou"
    new_word=""
    for ch in word:
        if ch in vowels:
            new_word=new_word+ch
    return new_word
word=input()
result=vowel(word)
print(result)


# def vowel(word):
#     length=len(word)
#     vowels="AEIOUaeiou"
#     new_word=""
#     for ch in word:
#         if ch in vowels:
#             if ch not in new_word:
#                 new_word=new_word+ch
#     return new_word
# word=input()
# result=vowel(word)
# print(result)