# -> Write a program to compute the factorial of a number entered by the user. Ensure the 
# -> input is a valid positive integer. If the user enters anything else, display an error 
# -> message such as "Invalid input! Please enter a positive integer."

fact = 1
num = int(input("Enter a number : "))
if num < 0 :
    print("Enter a valid integer\n"
          "Factorial exists for positive integer")
elif num == 0 or num == 1 :
    print(f"Factorial of {num} : 1")
else : 
    for i in range(1, num + 1) :
        fact *= i

    print(f"Factorial of {num} : {fact}")

