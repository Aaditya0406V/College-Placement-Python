# name = "aadityavidhale"
name = input()
n = len(name)
i,j=0,n-1
ispal = True
while i<j:
    if name[i]!=name[j]:
        print("Not Paliandrome")
        ispal = False
        break
    i+=1
    j-=1
if ispal:
    print("Palindrome")
