# write a program to create function 
# a.to make txt file 
# b.write some data into that txt file,,wap to sum number into file and read all even numbers for that files
# c.read all the data of that  txt file
def createfile():
    with open("goel.txt","r") as ob:
        name=input("enter the name")
        ob.write(name)
createfile()
def readfile():
    with open("goel.txt","r") as ob1:
        result=ob1.read()
        print(result)
readfile()