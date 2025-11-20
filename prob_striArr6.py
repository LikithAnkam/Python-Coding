#Count number of 1's

# arr=[int(x) for x in input().split()]
# max_count=0
# count=0
# for i in arr:
#     if i==1:
#         count+=1
#         if count>max_count:
#             max_count=count
#     else:
#         count=0
# print(count)


#Find number that appear one
# arr=[int(x) for x in input().split(",")]
# count=0
# for i in range(0,len(arr)):
#     for j in range(i+1,len(arr)):
#         if i==j:
#             count+=1
#     if count==0:
#         print(arr[i])
#         break

#Longest subarray

# N=int(input())
# A=int(input())
# arr=[int(x) for x in input().split(",")]
# max_count=0
# for i in range(0,N):
#     for j in range(i,N):
#         count=0
#         add=0
#         for k in range(i,j+1):
#             add+=arr[k]
#             count=count+1
#         if add==A:
#            max_count=max(max_count, j-i+1)

# print("Longest subArray",max_count)

N=int(input())
K=int(input())
count=0
arr=[int(x) for x in input().split(',')]
for i in range(N):
    add=0
    for j in range(i,N):
        add+=arr[j]
        if add==K:
            count=max(count,j-i+1)
print("count is :-",count)
         

