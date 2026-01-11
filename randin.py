import random
import math
i=1
for _ in range(1,51):
    a=random.binomialvariatt(0,200)
    b=random._instrandint(0,200)
    rd=a+b
    print(i,".","  ",a,"+",b,"=",end="")
    n=int(input(" "))
    if(n==rd):
        i=i+1
        
print("thankyou for using this quiz")
