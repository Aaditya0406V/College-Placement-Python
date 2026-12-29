name = input()
vowel = ['a','e','i','o','u']
found = []
for i in name:
    if i in vowel:
        if i not in found:
            found.append(i)
print(found)