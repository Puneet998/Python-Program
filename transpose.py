l1=[[1,2,3],
    [4,5,6]]
l2=[[0,0],
    [0,0],
    [0,0]]
for i in range(0,len(l1)):
    for j in range(0,len(l2)):
        l2[j][i]=l1[i][j]
print("l1=",l1)
print("l2=",l2)