a = 'silent'
b = 'listen'

n = len(a)

l = [0]*26
m = [0]*26

for i in range(n):
    l[ord(a[i])-ord('a')]+=1
    m[ord(b[i])-ord('a')]+=1
if l == m:
    print("Anagram")
else:
    print("Not Anagram")