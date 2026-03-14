drink = input("¿What drink do you want? (coffee, tea, juice): ")
amount = int(input("¿How many units do you want to buy?: "))

if drink == "coffee":
    price = 4000
elif drink == "tea":
    price = 3500
elif drink == "juice":
    price = 5000
else:
    price = 0
    print("Drink not available")

total = price * amount

print("Total to pay:", total)


