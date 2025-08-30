print("Hello! This is a small Personal Form.")
print("We will print values, types, and memory addresses using type() and id().")

# Inputs (casting to right types)
nme = input("Name please: ")
age_in_yrs = int(input("Your age: "))
h_in_m = float(input("Your height in meters: "))
favno = int(input("Your favourite number: "))

# Calculations
byear = 2025 - age_in_yrs

# Output using f-strings
print("\n-- Details Collected --")
print(f"Name: {nme} (Type: {type(nme)} , Memory Address: {id(nme)})")
print(f"Age: {age_in_yrs} (Type: {type(age_in_yrs)} , Memory Address: {id(age_in_yrs)})")
print(f"Height: {h_in_m} (Type: {type(h_in_m)} , Memory Address: {id(h_in_m)})")
print(f"Favourite Number: {favno} (Type: {type(favno)} , Memory Address: {id(favno)})")
print(f"\nYour birth year is around: {byear} (because you are {age_in_yrs} years old).")
print("Goodbye and explore Python more!")