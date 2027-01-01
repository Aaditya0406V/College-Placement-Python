arr = [[100,198,333,323],
       [122,232,221,111],
       [223,565,245,764]]
for i in arr:
    maxi = float("-inf")
    for j in i:
        maxi = max(maxi,j)
    print(maxi)