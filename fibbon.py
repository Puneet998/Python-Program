number=89
a=0
b=1
list1=[0,1]
for _ in range(0,101):
    c=a+b
    list1.append(c)
    a=b
    b=c
print(list1)
if(a in list1):
    print(number," is fibbonacci number")
