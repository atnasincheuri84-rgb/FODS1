import math

num = float(input("Enter a number: "))

print("Cube:", num**3)
print("Cube root:", round(num**(1/3), 4))

if num > 0:
    print("Natural log:", round(math.log(num), 4))
    print("Base-2 log:", round(math.log2(num), 4))
else:
    print("Natural log: undefined")
    print("Base-2 log: undefined")

print("Power 6:", num**6)
