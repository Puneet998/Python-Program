def removekth(s,n):
    str=" "
    for i in range(len(s)):
        if(i==n):
            continue
        else:
            str=str+s[i]
    return str
pr=removekth("mango",3)
print(pr)