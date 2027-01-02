arr = list(map(int,input().split()))
hashmap = {}
maxi = float("-inf")
a = b = 0
n = len(arr)
for i in range(0,n):
    for j in range(0,n):
        if i==j:
            continue
        else:
            if maxi<(arr[i]*arr[j]):
                maxi = arr[i]*arr[j]
                a = arr[i]
                b = arr[j]
print(a+b)