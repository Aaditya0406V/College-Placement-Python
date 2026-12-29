lst = [0,1,0,3,12,3,5,6,0,8,9,0,0,0,0,8,6]

i,j = 0,0
while j<len(lst):
    if lst[j]>0:
        lst[i],lst[j] = lst[j],lst[i]
        i+=1
    j+=1
print(lst)