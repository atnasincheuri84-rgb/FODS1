def sum_calculator():
    positive_sum = 0
    negative_sum = 0

    while True:
        print("\n--- Number Sum Menu ---")
        print("1. Enter a number")
        print("2. View current sums")
        print("3. Exit")
        
        choice = input("Select an option (1-3): ")

        if choice == '1':
            try:
                num = float(input("Enter a number: "))
                if num > 0:
                    positive_sum += num
                elif num < 0:
                    negative_sum += num
                print(f"Recorded {num}.")
            except ValueError:
                print("Invalid input! Please enter a valid numerical value.")

        elif choice == '2':
            print("-" * 20)
            print(f"Total Sum of Positive Numbers: {positive_sum}")
            print(f"Total Sum of Negative Numbers: {negative_sum}")
            print("-" * 20)

        elif choice == '3':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid selection. Please choose 1, 2, or 3.")
sum_calculator()

        