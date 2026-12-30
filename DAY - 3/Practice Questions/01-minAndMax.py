arr = [55,3,9,2,8]

maxi = float("-inf")
mini = float("inf")

for i in arr:
    maxi = max(i,maxi)
    mini = min(i,mini)
print("Max : ",maxi)
print("Min : ",mini)