lst1 = [1,2,2,1]
lst2 = [2,2]
c = []
for i in lst1:
    if i in lst2 and i not in c:
        c.append(i)

print(c)