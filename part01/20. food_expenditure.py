# Write your solution here
cafeteria = int(input("How many times a week do you eat at the student cafeteria? "))
lunch = float(input("The price of a typical student lunch? "))
groceries = float(input("How much money do you spend on groceries in a week? "))

lunch_total = cafeteria * lunch
lunch_daily = lunch_total / 7
grocery_daily = groceries / 7

daily = lunch_daily + grocery_daily
weekly = lunch_total + groceries

print("Average food expenditure:")
print(f"Daily: {daily} euros")
print(f"Weekly: {weekly} euros")