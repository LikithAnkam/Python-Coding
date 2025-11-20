arr=[int(x) for x in input().split(",")]
small=arr[0]
sec_small=arr[1]
large=arr[0]
sec_large=arr[1]

for i in arr:
    if i<small:
        sec_small=small
        small=i
    elif i>small and i<sec_small:
        sec_small=i
    if i>large:
        sec_large=large
        large=i
    elif sec_large<i<large:
        sec_large=i


print("smallest is ",small)
print("second smallest is ",sec_small)
print("largest is ",large)
print("second largest is ",sec_large)
