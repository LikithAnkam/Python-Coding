n=int(input())
while n>0:
    num=int(input())
    arr=[int(x) for x in input().split(" ")][:num]
    arr.sort()
    print("Sorted array:-",arr)
    max_num=arr[0]
    count=0
    for i in arr:
        if i>max_num:
            count+=1
    print(count)
    n-=1
