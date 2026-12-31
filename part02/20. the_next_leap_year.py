# Write your solution here

year = int(input("Year: "))
next_leap = year

while True:
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        next_leap += 1
        if (next_leap % 400 == 0) or (next_leap % 4 == 0 and next_leap % 100 != 0):
            break
    else:
        next_leap += 1
        if (next_leap % 400 == 0) or (next_leap % 4 == 0 and next_leap % 100 != 0):
            break
print(f"The next leap year after {year} is {next_leap}")