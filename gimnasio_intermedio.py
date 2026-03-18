low = 0
half = 0
high = 0


for i in range(1, 6):
    print("Registration of the person", i)

    name = input("Enter the name: ")
    day = int(input("Enter the number of days attended during the week : "))
    minutes = float(input("Enter the average minutes trained per day: "))

    
    if day < 3:
        commitment = "Low commitment"
        low += 1
    elif day >= 3 and day <= 4:
        commitment = "Half commitment"
        half += 1
    else:
        commitment  = "High commitment"
    high += 1


    print("Person:", name)
    print("Average minutes per day:", minutes)
    print("Comitment level:", commitment)
    print("-----------------------------")


print("FINAL SUMMARY")
print("People with low commitment:", low)
print("People with half commitment:", half)
print("People with high commitment:", high)