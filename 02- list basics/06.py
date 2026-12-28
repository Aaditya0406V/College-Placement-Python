arr = [1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1] = arr[i]
for i in arr:
    print(i,end=" ")