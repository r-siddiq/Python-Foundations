################################
# Author: Rahim Siddiq
# Basic Math Operations
################################

# Exercise 1
print("Hello, World")

name = input("please enter your name: ")
print("Welcome Mr.", name)

rooms = int(input("How many rooms?: "))
price = float(input("Select price per room: "))
print("Price per room is", price)
print("Number of rooms reserved:", rooms)

price = price + (price * 10 / 100)
total = rooms * price
print("Total price after 10% tax:", total)

# Problem 1
print("Please enter two numbers to be added together")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
sum = x + y
print(x, "+", y)
print("Sum:", sum)

# Problem 2
print("Difference Calculator")
print("Please enter two numbers")
x = int(input("Enter first number: "))
y = int(input("Enter second number to be subtracted from first: "))
diff = x - y
print(x, "-", y)
print("Difference:", diff)

# Problem 3
print("Please enter two numbers to be multiplied")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
mult = x * y
print(x, "*", y)
print(mult)

# Problem 4
print("Please enter two numbers to be divided")
x = int(input("Enter first number: "))
y = int(input("Enter second number to divide the first: "))
div = x / y
print(x, "/", y)
print(div)

# Problem 5
print("Exponential Calculator")
print("Please enter two numbers, the first will be raised to the power of the second")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
exp = x ** y
print(x, "**", y)
print(exp)

# Problem 6
print("Remainder division")
print("Please enter two numbers, the first will be divided by the second and will find any remainders")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
divr = x % y
print(x, "/", y)
print("Remainder:", divr)

# Problem 7
print("Whole integer division")
print("Please enter two numbers, the first will be divided by the second, result rounded down to whole number")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
divw = x // y
print(x, "/", y)
print(divw)