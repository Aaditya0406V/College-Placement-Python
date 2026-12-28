dit = {}
dit[(1,2,4)] = 8
dit[(4,2,1)] = 10
dit[(1,2)] = 12
sum = 0
for k in dit:
    sum += dit[k]
print(sum)
print(dit)