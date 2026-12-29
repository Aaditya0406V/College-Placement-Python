#duplicate print
name = "aadityavidhale"
dict = {}
for i in name:
    if i in dict:
        dict[i] = dict[i]+1
    else:
        dict[i] = 1
for k,v in dict.items():
    # if v>1:
    print(k+" ->",v)