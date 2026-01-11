import random
import math
lower=int(input("Enter the lower number="))
upper=int(input("Enter the upper number="))
x=random.randint(lower,upper)
print("you have a",round(math.log(upper-lower+1,2)),"chances for guess the real right number")
count=0
while count<round(math.log(upper-lower+1,2)):
    count=count+1
    guessnumber=int(input("guess the number="))
    if guessnumber==x:
        print(" ***Congratulation*** \n the both number are matched")
        break
    elif guessnumber>x:
        print("guess number is high")
    elif guessnumber<x:
        print("guess number is low")
if count>=round(math.log(upper-lower+1,2)):
    print("so the real number is ",x)
    print("********thankyou********")
