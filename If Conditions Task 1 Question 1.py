height_unit = input("Enter height unit (m for meters, cm for centimeters): ")
height = float(input("Enter height: "))

weight_unit = input("Enter weight unit (kg for kilograms, g for grams): ")
weight = float(input("Enter weight: "))

# Convert height to meters
if height_unit == "cm":
    height = height / 100

# Convert weight to kilograms
if weight_unit == "g":
    weight = weight / 1000

bmi = weight / (height ** 2)

if bmi >= 30:
    print("Obesity")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")