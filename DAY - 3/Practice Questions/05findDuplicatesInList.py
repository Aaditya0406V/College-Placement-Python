n = int(input())
# arr = [4,3,2,7,8,2,1,5,5]
arr =list(map(int,input().split())) 
unique = []
dup = []
for i in arr:
    if i in arr:
        if i not in unique:
            unique.append(i)
        elif i in unique:
            dup.append(i)
print(dup)