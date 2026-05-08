#Python weight converter

weight = input("Enter your age: ")
unit = input("Kilogram or Pound? (K or P): " )

if unit <= 30:
    weight = weight*2.205
    unit = "Lbs."
elif unit == "P":
    weight = weight/2.205
    unit = "Kgs"
else:
     print(f"{unit} was not Valid")

print(f"your weight is: {round(weight, 2)1} {unit}")

print(f"")