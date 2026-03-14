total_sold = 0
customers = 0

cono_cont = 0
glass_cont = 0
banana_cont = 0

while True:
    product = input("Enter the product (cono, vaso, banana split) o 'exit': ")

    if product == "exit":
        break

    amount = int(input("Enter quantity: "))

    if product == "cono":
        total = amount * 3000
        cono_cont += amount
    elif product == "vaso":
        total = amount * 4000
        vaso_cont += amount
    elif product == "banana split":
        total = amount * 9000
        banana_cont += amount
    else:
        print("Product not valid")
        continue

    print("Total to pay:", total)

    total_sold += total
    customers += 1


if cono_cont > vaso_cont and cono_cont > banana_cont: 
    more_orders = "cono"
elif vaso_cont > cono_cont and vaso_cont > banana_cont:
    more_orders = "vaso"
else:
    more_orders = "banana split"

print("Total sold:", total_sold)
print("Customers served:", customers)
print("Most ordered product:", more_orders)