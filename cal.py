n=input("enter the string=")

if(n=="yes"):
            print("enter the operation(+,-,*,%,/,**,//)")
            op =input("enter the any symbol=")
            if(op=="+"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a+b
                print("the sum of",a,"and",b,"=",c)
            elif(op=="-"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a-b
                print("the sub of",a,"and",b,"=",c)
            elif(op=="*"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a*b
                print("the mul of",a,"and",b,"=",c)
            elif(op=="/"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a/b
                print("the div of",a,"and",b,"=",c)
            elif(op=="%"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a%b
                print("the module of",a,"and",b,"=",c)
            elif(op=="//"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a//b
                print("the div int of",a,"and",b,"=",c)
            elif(op=="**"):
                a=int(input("enter the value="))
                b=int(input("enter the value="))
                c=a**b
                print("the power of",a,"and",b,"=",c)
            else:
                print("you choose default operation")
       
else:
        print("thankyou for using calculater")
           
 



