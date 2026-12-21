
import math

history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculator Functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return math.pow(a, b)

def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot find square root of negative number")
    return math.sqrt(a)

def logarithm(a):
    if a <= 0:
        raise ValueError("Logarithm requires a positive number")
    return math.log(a)

def sine(a):
    return math.sin(math.radians(a))

def cosine(a):
    return math.cos(math.radians(a))

def tangent(a):
    return math.tan(math.radians(a))


# Main Program
while True:

    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "0":
        print("Calculator Closed")
        break

    try:

        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            elif choice == "4":
                result = divide(a, b)

            elif choice == "5":
                result = power(a, b)

        elif choice in ["6", "7", "8", "9", "10"]:
            a = float(input("Enter number: "))

            if choice == "6":
                result = square_root(a)

            elif choice == "7":
                result = logarithm(a)

            elif choice == "8":
                result = sine(a)

            elif choice == "9":
                result = cosine(a)

            elif choice == "10":
                result = tangent(a)

        elif choice == "11":
            print("\n--- CALCULATION HISTORY ---")
            for item in history:
                print(item)
            continue

        else:
            print("Invalid Choice")
            continue

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except OverflowError:
        print("Error: Number is too large")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    else:
        print("Result:", result)
        history.append((choice, result))

    finally:
        print("Audit Status: Calculation attempt completed")

print("\nFinal Calculation History:")
print(history)
