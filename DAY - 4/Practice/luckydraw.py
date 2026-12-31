n = int(input())
target = int(input())
arr = list(map(int,input().split()))
# count = 0
# hashmap = {}
# for i in arr:
#     rem = abs(target-i)
#     if rem in hashmap:
#         count+=hashmap[rem]
#     hashmap[i] = hashmap.get(i,0)+1
# print(count)

count = 0
hashmap = {}

for i in arr:
    if i - target in hashmap:
        count += hashmap[i - target]

    # if i + target in hashmap:
    #     count += hashmap[i + target]

    hashmap[i] = hashmap.get(i, 0) + 1

print(count)