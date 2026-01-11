
def prime(n):
    x=1
    for i in range(2,n-1):
        if(n%i==0):
            x=0
            break
        return x
        
    
y=eval(input("enter the number="))
m=prime(y)
if(m==1):
    print("prime")
else:
    print("not prime")
