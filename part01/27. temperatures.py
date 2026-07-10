# Write your solution here
fahr = int(input("Please type in a temperature (F): "))

cels = (fahr - 32) * (5/9)

print(f"{fahr} degrees Fahrenheit equals {cels} degrees Celsius")

if cels < 0:
    print("Brr! It's cold in here!")