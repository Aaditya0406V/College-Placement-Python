password = input()
count = 0
for i in password:
    if not i.isalnum():
        count+=1
print(count)
