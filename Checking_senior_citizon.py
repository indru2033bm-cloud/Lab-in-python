name = input("Enter Name: ")
year = int(input("Enter year of birth: "))

age = 2026 - year
if age >= 60:
    print(f"{name} is senior citizen")
else:
    print(f"{name} is not senior citizen")
print("Age:",age)