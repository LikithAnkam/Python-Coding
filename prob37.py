def unique_num():
    n=int(input("enter number:"))
    num=[int(x) for x in input("enter values:").split()][:n]
    for i in range(0,len(num)):
        count=0
        for j in range(0,len(num)):
            if num[i]==num[j]:
                count+=1
        if count==1:
            print(num[i],end=" ")
unique_num()