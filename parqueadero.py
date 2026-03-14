hour = int (input("Enter how many hours the car was in the parking lot: "))

if hour == 1: 
    total = 5000
elif hour > 1 : 
    total = 5000 + (hour - 1) * 3000
else:
    total = 0
    print("Invalid hours")
print("The total amount to pay is:", total)

