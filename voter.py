age=int(input("Enter your age:"))
country=input("Enter your country:")
if age > 18 and country == "Nepal":
    if age>100:
        print("Invalid age.")
    else:
        print("You are eligible to vote.")
elif age >= 18 and country == "Nepal":
    print("Now you can make your voter card.")
else:
    print("You are not eligible to vote.")
