age = int(input("Enter or age: "))

if age < 13:
    print("You cannot enter the gym")
elif age <= 17:
    print("He belongs to the youth class")
elif age <= 59:
    print("It belongs to the general class")
else:
    print("He belongs to the senoir class")
    