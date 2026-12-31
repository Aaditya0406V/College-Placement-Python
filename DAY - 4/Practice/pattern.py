# i,j=1,5
# n,m = i,j
# while i <= m and j >= n:
#     if i!=j:
#         print(i,j)
#     i+=1
#     j-=1

# Using for loop:

for i,j in zip(range(1,6),range(5,0,-1)): #zip is used for accessing multiple range functions at same time
    if i==j:
        continue
    print(i," ",j)
