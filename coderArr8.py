# Remove Duplicates from an Array 
# Problem: Write a function to remove duplicate values from an array. 
# Testcase 1: 
# Input: [1, 2, 2, 3, 4, 4, 5] 
# Output: [1, 2, 3, 4, 5]


# arr=[int(x) for x in input().split(",")]
# new_arr=[]
# count=0
# for i in range(len(arr)):
#     count=0
#     for j in range(i+1, len(arr)):
#         if arr[i]==arr[j]:
#             count+=1
#     if count==0:
#         new_arr.append(arr[i])
# print("duplicate array:-",new_arr)


# arr=[int(x) for x in input().split(",")]
# my_set=set()
# for i in arr:
#     my_set.add(i)
# new_arr= list(my_set)
# print(new_arr)
# ---------------------------------------------------------------------------------------------------------------------------------------------

# Check if Array is Sorted 
# Problem: Write a function to check if an array is sorted in ascending  order.  
# Testcase 1: 
# Input: [1, 2, 3, 4, 5] 
# Output: true 


# arr=[int(x) for x in input().split(",")]
# is_sorted=True

# for i in range(len(arr)-1):
#     print(arr[i])
#     print(arr[i+1])
#     if arr[i]>arr[i+1]:
#         is_sorted=False
#         break
# if is_sorted:
#     print("True")
# else:
#     print("False")

#--------------------------------------------------------------------------------------------------------------------------------------------------
#Reverse Array

# arr=[int(x) for x in input().split(",")]
# length=len(arr)
# start=0
# end=length-1
# temp=[]
# while start<end:
#     temp=arr[start]
#     arr[start]=arr[end]
#     arr[end]=temp
#     start+=1
#     end-=1

# print("Reversed Array : ",arr)

arr=[int(x) for x in input().split(",")]
arr.reverse()
print(arr)
