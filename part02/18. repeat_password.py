# Write your solution here

password = input("Password: ")

while True:
    match = input("Repeat password: ")
    if password != match:
        print("They do not match!")
    elif password == match:
        break
print("User account created!")