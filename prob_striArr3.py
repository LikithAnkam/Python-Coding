# arr=[int(x) for x in input().split(",")]
# length1=len(arr)
# arr2=[]
# for i in arr:
#   if i>0:
#     arr2.append(i)
# length2=len(arr2)
# for i in range(0,length2):
#   arr[i]=arr2[i]
# for i in range(length2,length1):
#   arr[i]=0
  
# print(arr)
  
arr=[int(x) for x in input().split(",")]
j=-1
for i in range(len(arr)):
    if arr[i]==0:
        j=i
        break
if j==-1:
    print(arr)
else:
    for i in range(j+1,len(arr)):
        if arr[i]!=0:
            arr[i],arr[j]=arr[j],arr[i]
            j=j+1
    print(arr)

        
    