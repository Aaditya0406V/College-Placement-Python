vowel = ['a','e','i','o','u']
vcot = 0
ccot = 0
name = input()
for i in name:
    if i in vowel:
        vcot+=1
    else:
        ccot+=1

print("Vowels -> ",vcot)
print("Consonants -> ",ccot)