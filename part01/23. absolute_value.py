# Write your solution here
number = int(input("Please type in a number: "))

if number < 0:
    positive = number * -1
    print(f"The absolute value of this number is {positive}")

if number >= 0:
    print(f"The absolute value of this number is {number}")