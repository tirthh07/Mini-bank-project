total = 0
total_item = 0

while True:
    print("\n----- CUISINE MENU -----")
    print("1. Gujarati")
    print("2. Mexican")
    print("3. Chinese")
    print("4. Punjabi")
    print("5. Exit")

    choice = int(input("Select Cuisine: "))

    if choice == 1:
        print("\nGujarati Menu")
        print("1. Dhokla - Rs 20")
        print("2. Thepla - Rs 50")

        item = int(input("Select items"))
        qty = int(input("Enter Quantity"))
        total_item.append(item)

        if item == 1:
            total += 20 * qty 
        else :
            total += 50 * qty
    elif choice == 2:
        print("\nMexican Menu")
        print("1. Tacos - Rs 70")
        print("2. Burrito - Rs 90")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))
        total_item.append(item)

        if item == 1 :
            total += 70 * qty 
        else :
            total += 90 * qty
    elif choice == 3:
        print("\nChinese Menu")
        print("1. Chinese Bhel - Rs 50")
        print("2. Noodles - Rs 40")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))
        total_item.append(item)

        if item == 1:
            total += 50 * qty
        elif item == 2:
            total += 40 * qty

    elif choice == 4:
        print("\nPunjabi Menu")
        print("1. Punjabi Chole - Rs 60")
        print("2. Punjabi Paneer - Rs 30")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))
        total_item.append(item)

        if item == 1:
            total += 60 * qty
        elif item == 2:
            total += 30 * qty

    elif choice == 5:
        break
    
    else :
        print("Invalid choice")

print("Items:",total_item)
print("Total Bill Amount ->",total)
print("Thank you 😊")


            
