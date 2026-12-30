n = int(input("Enter number of rows : "))
for i in range(1,n+1):
    for i in range(1,n+2-i):
        print(chr(65+n-i),end=" ")
    print()