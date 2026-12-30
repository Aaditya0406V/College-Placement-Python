arr = [2,3,8,4,9,3,4,3,8,8]

largest = float("-inf")
seclargest = float("-inf")

for i in arr:
    if i > largest:
        seclargest = largest
        largest = i
    if i > seclargest and i < largest :
        seclargest = i
print(largest,seclargest)
