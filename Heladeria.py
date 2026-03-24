vanilla = 0
chocolate = 0
fstrawberry = 0

for i in range(5):
    flavor = input("Enter the flavor(vanilla, chocolate o strawberry): ")

    if flavor == "vanilla":
        vanilla += 1
    elif flavor == "chocolate":
        chocolate += 1
    elif flavor == "strawberry":
        strawberry += 1
    else:
        print("Flavor not valid")

print("Orders of vanilla:", vanilla)
print("Orders of chocolate:", chocolate)
print("Orders of strawberry:", strawberry)







