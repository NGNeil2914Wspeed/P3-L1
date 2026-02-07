def check(nput):
    thing = input(nput)
    if (thing=="divide"):
        return 1
    elif (thing=="multiply"):
        return 2
    elif (thing=="add"):
        return 3
    else:
        return 4
def dmas(op, num1, num2):
    if (op==1):
        print (num1/num2)
    elif (op==2):
        print (num1*num2)
    elif (op==3):
        print (num1+num2)
    else:
        print (num1-num2)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
dmas(check("Enter divide multiply add or subtract: "), num1, num2)