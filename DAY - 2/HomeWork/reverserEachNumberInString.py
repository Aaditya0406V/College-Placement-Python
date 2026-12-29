str = "Aaditya Vidhale is the greatest filmmaker"

arr = str.split()

for i in range(len(arr)):
    arr[i] = arr[i][::-1]
print(arr)