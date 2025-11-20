
arr1={int(x) for x in input().split(",")}
arr2={int(y) for y in input().split(",")}
print(arr1.union(arr2))

#if inbuilt function not use 
arr1 = [int(x) for x in input().split(",")]
arr2 = [int(y) for y in input().split(",")]

union_result = []

for i in arr1:
    if i not in union_result:
        union_result.append(i)

for j in arr2:
    if j not in union_result:
        union_result.append(j)

print(union_result)

#if we have to use only sets

arr1 = {int(x) for x in input().split(",")}
arr2 = {int(y) for y in input().split(",")}
union_result = set()
for elem in arr1:
    union_result.add(elem)
for elem in arr2:
    union_result.add(elem)

print(union_result)

#Find most consecutive ones 
arr=[int(x) for x in input().split()]
max_count=0
count=0
for i in arr:
    if i==1:
        count+=1
        if count>max_count:
            max_count=count
    else:
        count=0
print(count)
