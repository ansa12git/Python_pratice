import calcumodule
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")    
choice = int(input("Enter choice (1-4): "))

if choice == 1:
    print("Result:", calcumodule.add(num1, num2))
elif choice == 2:
    print("Result:", calcumodule.subtract(num1, num2))
elif choice == 3:
    print("Result:", calcumodule.multiply(num1, num2))
elif choice == 4:
    print("Result:", calcumodule.divide(num1, num2))    
else:
    print("Invalid choice")