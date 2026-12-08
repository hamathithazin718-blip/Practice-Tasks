pi = 3.14159

radius = float(input("\nEnter the radius of the circle: "))

diameter = 2 * radius
circumference = 2 * pi * radius
area = pi * (radius ** 2)


print(f"\nCircle Calculations for Radius = {radius}:")
print(f"\nDiameter: {diameter:.2f}")
print(f"\nCircumference: {circumference:.2f}")
print(f"\nArea: {area:.2f}")
