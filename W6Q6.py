import math
def Tri_Area(a,b,c):
    s = (a + b + c)/2
    ar = math.sqrt((s*(s-a)*(s-b)*(s-c)))
    return ar

x = int(input("Enter 1st side : "))
y = int(input("Enter 2nd side : "))
z = int(input("Enter 3rd side : "))

area = Tri_Area(x, y, z)

if x==y==z:
    print(f"Equilateral Traingle with Area {area:.2f}")
elif x==y or y == z or x == z:
    print(f"Isosceles Traingle with Area {area:.2f}")
else:
    print(f"Scalen Traingle with Area {area:.2f}")
    
