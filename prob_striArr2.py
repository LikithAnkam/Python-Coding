arr=[int(x) for x in input().split(",")]
# arr2=set(arr)
# print(list(arr2))
arr1=[]
for i in arr:
    if i not in arr1:
        arr1.append(i)    
print("Array without duplicates :-",arr1)


# from typing import List

# def removeDuplicates(arr: List[int]) -> int:
#     st = set()
#     for i in range(len(arr)):
#         st.add(arr[i])
#     k = len(st)
#     j = 0
#     for x in st:
#         arr[j] = x
#         j += 1
#     return k


# if __name__ == "__main__":
#     arr = [1, 1, 2, 2, 2, 3, 3]
#     k = removeDuplicates(arr)
#     print("The array after removing duplicate elements is ")
#     for i in range(k):
#         print(arr[i], end=" ")