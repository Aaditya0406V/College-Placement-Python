a = {"C":1,"A":1,"B":2}
b = {"D":1,"A":2,"B":2}
for k,v in a.items():
    if k in b and a[k]==b[k]:
        print(k,v)

