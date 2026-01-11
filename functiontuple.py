
# wap to take number and print sum of cube of each digit of number

def cube(n):
    x=n*n*n
    return x
x=int(input("enter the number"))
while(x>0):
    digit=x%10
    print(digit,cube(digit))
    x=x//10
    
# even digit of number
'''
def evev(n):
    if (n%2==0):
        print(n,"==even")
x=int(input("enter the number"))
while(x>0):
    digit=x%10
    evev(digit)
    x=x//10
'''
# prime
'''
def prime(n):
    m=1
    for i in range(2,n-1):
        
        if(n%i==0):
            m=0
            break
    if(m==1):
        print(n,"prime")
    # else:
    #     print(n,"not prime")
x=int(input("enter the number"))
while(x>0):
    digit=x%10
    prime(digit)
    x=x//10
  '''  

