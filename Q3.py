number = int(input("Enter a number:"))
if number > 0:
    if number % 2 == 0:
        print(f"{number} is positive and even.")
    else:
        print(f"{number} is positive and odd.")

elif number < 0:
        if number % 2 == 0:
            print(f"{number} is negative and even.")
        else:
            print(f"{number} is negative and odd.")

else:
        print("The number is zero (neither positive nor negative).")

classify_number()
                           