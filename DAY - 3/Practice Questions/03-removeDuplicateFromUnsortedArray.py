arr = [2,3,8,4,9,3,4,3,8,8,5,5,6,8]
newarrr = []
for i in arr:
    if i in arr:
        if i not in newarrr:
            newarrr.append(i)
print(newarrr)