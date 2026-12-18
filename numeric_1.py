#python basics
#1. None type
number = None

#2. numeric datatypes
i = 10     #int
y = 10     #y and i are referring to the same memory location(for memory optimization)

y = 20     #if new value is assigned, then new object of 20 will be created

x = 1000.0           #float
equ = 10 + 10j       #complex

print("i is : " ,i)
print("x is : " ,x)
print("equ is : ",equ)


#type casting in python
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
else :
    print("numberOne < numberTwo")