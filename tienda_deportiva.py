counter = 0

for i in range(6):
    price = int(input("Enter the price of the sports product: "))

    if price > 100000:
        counter = counter + 1

print("Number of products that cost more than 100000:", counter)