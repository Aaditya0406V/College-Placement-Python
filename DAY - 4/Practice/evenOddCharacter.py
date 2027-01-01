str = input()
n = len(str)
for i in range(n):
    if i%2 == 0:
        print(str[i],end=",")
print()
for i in range(n):
    if i %2!=0:
        print(str[i],end=",")
