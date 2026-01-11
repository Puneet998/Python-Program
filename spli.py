def digit(sentence):
    number = 0
    for i in sentence:
        if i.isdigit():
            number=number + 1
    return number
def uppercase(sentence):
    capital=0
    for i in sentence:
        if i.isupper():
            capital=capital+1
    return capital
def lowercase(sentence):
    small=0
    for i in sentence:
        if i.islower():
            small=small+1
    return small

sentence = input("Enter a sentence: ")
dig= digit(sentence)
capi= uppercase(sentence)
sma = lowercase(sentence)
print("Digit=",dig)
print("uppercase=",capi)
print("lowercase=",sma)