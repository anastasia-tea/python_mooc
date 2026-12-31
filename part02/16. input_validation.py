from math import sqrt
# Write your solution here

while True:
    number = int(input("Please type in a number: "))
    if number < 0:
        print("Invalid number")
    elif number > 0:
        square_root = sqrt(number)
        print(f"{square_root}")
    elif number == 0:
        break
print("Exiting...")