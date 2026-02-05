import  math
from math import pi
a = int(input("Enter a number : "))
print(math.sqrt(a))
print("Area of circle is : ")
r1 = int(input("Enter radius : "))
print(pi*r1*r1)
print("Trigonometric functions ")
t1 = int(input("Enter angle "))
rad = math.radians(t1)
print("Radians : ",rad)
print("Sin angle : ",math.sin(rad))
print("Cos angle : ",math.cos(rad))
print("Tan angle : ",math.tan(rad))