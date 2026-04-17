# -> Write a program to find all numbers between 1000 and 2500 (inclusive) that are 
# -> divisible by 9 but not by 6. Extend the program so that the range limits (1000 and 2500) 
# -> can also be entered by the user.

def fixed_range() :
    i = 0
    for i in range(1000, 2500 + 1) :
        if i % 9 == 0 and i % 6 != 0:
            print(i, end=" ")

def inputed_range() :    
    start = int(input("Enter the starting range : "))
    ending = int(input("Enter the ending range : "))
    for i in range(start, ending) :
        if i % 9 == 0 and i % 6 != 0 :
            print(i, end=" ")

print("\nProgram is divided into 2 parts:\n", 
      "1. One is the default range\n",
      "2. Another is input range from you!\n")
print()
print("Default one")
print()
fixed_range()
print()
print()
print("User input in ranging value : ")
inputed_range()



    