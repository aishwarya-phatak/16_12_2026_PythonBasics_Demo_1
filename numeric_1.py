#python basics
#1. None type
number = None
print(number)

#2. numeric datatypes
i : int = 10     #int
y : int = 10     #y and i are referring to the same memory location(for memory optimization)

y : int = 20     #if new value is assigned, then new object of 20 will be created

x : float= 1000.0         #float
equ : complex= 10 + 10j       #complex

print("i is : " ,i)
print("x is : " ,x)
print("equ is : ",equ)

#type casting in python
num1 = 10
num1 = float(i)
print("num1 is : " ,num1)

#boolean
m = True
n = False
print("m is : " ,m)

numberOne = 10
numberTwo = 20

#conditional statements
if numberOne > numberTwo:
    print("numberOne > numberTwo")
else:
    print("numberOne > numberTwo")