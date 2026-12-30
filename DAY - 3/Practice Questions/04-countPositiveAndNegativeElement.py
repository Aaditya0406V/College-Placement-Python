arr = [
    12, -5, 8, -19, 0, 23, -7, 4, -11, 15,
    -2, 9, -16, 6, -3,
    0, 0,                    # Multiple zeros
    5, 5, -5, -5,            # Duplicates
    999999, -999999,         # Large values
    1, -1,                   # Opposite values
    2, -2, 2, -2             # Repeated positive/negative pairs
]

pcnt = ncnt = zcnt = 0
for i in arr:
    if i < 0:
        ncnt+=1
    elif i > 0:
        pcnt+=1
    else:
        zcnt+=1
print("Positive : ",pcnt)
print("Negative : ",ncnt)
print("Zeroes : ",zcnt)