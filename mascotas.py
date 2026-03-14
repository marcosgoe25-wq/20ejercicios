pets = input("Enter the name of your pet:(dog,cats,rabit): ")

if pets == "dog":
    print("Recommendation: Food for dogs")
elif pets == "cat":
    print("Recommendation: Food for cats")
elif pets == "rabit":
    print("Recommendation: Food for rabbits")
else:
    print("Pet not recognized")
    
    while True:
        pets = input("Enter the name of your pet:(dog,cats,rabit): ")
        if pets in ["dog", "cat", "rabit"]:
            break
        else:
            print("Pet not recognized, please try again.")