import sys

n,start,end=map(int,input().split())


arr = list(map(int,input().split()))
ans = []
for i in arr:
    if i>=start and i<=end:
        ans.append(i)
print(*ans)