arr = list(map(int,input().split()))
unique = []
count = 0
for i in arr:
    if i in unique:
        count+=1
    else:
        unique.append(i)
if unique == []:
    print("-1")
else:
    print(count)