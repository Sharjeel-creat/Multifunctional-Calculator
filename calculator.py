# Making my first calculator project

print("\nChoice operation.")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Square")
print("6. Cube")

choice = input("Enter choice (1,2,3,4,5,6):")

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Cannot divide by zero."
    return x / y


def square(x):
    return x ** 2

def cube(x):
    return x ** 3

if choice in ('1', '2', '3', '4'):
    num1 = float(input("Enter First Number:"))
    num2 = float(input("Enter second number:"))

if choice == '1':
    print("Result:", add(num1, num2))

elif choice == '2':
    print("Result:", subtract(num1, num2))

elif choice == '3':
    print("Result:", multiply(num1, num2))

elif choice == '4':
    print("Result:", divide(num1, num2))

elif choice == '5':
    num = float(input("Enter Number to be Squared:")) 
    print("Result:", square(num))   

elif choice == '6':
    num = float(input("Enter Number to be cubed:"))
    print("Result:", cube(num))    

else:
    print("Invalid choice")