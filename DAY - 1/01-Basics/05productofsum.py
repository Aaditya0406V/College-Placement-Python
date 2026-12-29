lst = [1,2,3,4]

lt = []
for i in range(len(lst)):
    prod = 1
    for j in range(len(lst)):
        if i == j:
            continue
        prod = prod*lst[j]
    lt.append(prod)
print(lt)