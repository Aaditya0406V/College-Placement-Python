n = int(input())
arr = list(map(int,input().split()))
adj = []
for i in range(0,len(arr)-1):
    s = abs(arr[i] - arr[i+1])
    adj.append(s)
sum = 0
for i in adj:
    sum+=i
print(sum)
