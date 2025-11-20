# Find the Largest Element in an Array 
# Problem: Write a function to return the largest number in an array. 
# Testcase 1: 
# Input: [3, 1, 4, 1, 5, 9] 
# Output: 9 
# Explanation: 
# In the array [3, 1, 4, 1, 5, 9], the largest number is 9. 


# arr=[int(x) for x in input("enter values:-").split(",")]
# large_num=arr[0]
# for i in arr:
#     if large_num<i:
#         large_num=arr[i]
# print("largest number is ",large_num)


# Find the Second Largest Element 
# Problem: Write a function to return the second largest number in an array. 
# Testcase 1: 
# Input: [3, 1, 4, 1, 5, 9] 
# Output: 5 



# arr=[int(x) for x in input().split(",")]
# large_num=arr[0]
# for i in arr:
#     if i>large_num:
#         large_num=i
# secondlarge_num=arr[0]
# for i in arr:
#     if i>secondlarge_num and i< large_num:
#         secondlarge_num=i
# print("large_num is :",large_num)
# print("secondlarge_num is:",secondlarge_num) 


# Sum of All Elements 
# Problem: Write a function that returns the sum of all elements in an array. 
# Testcase 1: 
# Input: [1, 2, 3, 4] 
# Output: 10

# arr=[int(x) for x in input().split(",")]
# sum=0
# for i in arr:
#     sum+=i
# print("sum is : ",sum)

# Sum of Even Numbers 
# Problem: Write a function that returns the sum of all even numbers in an  array. 
# Testcase 1: 
# Input: [1, 2, 3, 4, 5] 
# Output: 6 

# arr=[int(x) for x in input().split(",")]
# sum=0
# for i in arr:
#     if i%2==0:
#         sum+=i
# print(sum)