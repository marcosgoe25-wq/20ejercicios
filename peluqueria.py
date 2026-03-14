hour = int(input("Enter the customer's arrival time (0-23): "))

if 6 <= hour <= 11:
    print("morning")
elif 12 <= hour <= 17:
    print("afternoon")
elif 18 <= hour <= 22:
    print("evening")
else:
    print("out of hours")  
     
     
     



