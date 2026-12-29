s = "The quick brown fox jumps over the lazy dog"
s = s.lower()
lst = [0]*26
for i in s:
    if 'a' <= i <= 'z':
        lst[ord(i)-ord('a')]+=1
if 0 not in lst:
    print("Pangram")
else:
    print("Not Pangram")