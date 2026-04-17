# -> Write a program to display all prime numbers within a user-defined range. Additionally,
# -> print the count of prime numbers in that range along with their sum

start = int(input("Enter the starting range : "))
end = int(input("Enter the ending range : "))

print()
print("Prime number are as follow : ")

count = 0
total_sum = 0

for prime in range(start, end + 1) :
    if prime < 2 :
        continue

    isPrime = True
    i = 2
    while i <= prime - 1 :
        if prime % i == 0: # -> non prime
            isPrime = False
            break
        i += 1

    if isPrime == True :
        print(prime, end=" ")
        count += 1
        total_sum += prime

print()
print()
print(f"Total count of prime number : {count}")
print(f"It's total sum : {total_sum}")