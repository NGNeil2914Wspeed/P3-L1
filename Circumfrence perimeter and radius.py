import math

pii = math.pi

def getint(question):
    while True:
        try:
            a = int(input(question))
            return a
        except ValueError as e:
            print (f"{e}\nPlease enter a whole number")

r = getint("Please enter the radius of the circle")
circumfrence = 2* pii * r

print (f"The circumfrence is {circumfrence}")

l = getint("Please enter the lengthb of the rectangle")
b = getint("Please enter the breadth of the rectangle")

are = l*b
perimeter = (l+b)*2

print (f"Area: {are}")
print (f"perimeter: {perimeter}")
