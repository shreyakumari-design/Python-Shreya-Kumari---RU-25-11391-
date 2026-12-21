
import math

while True:
    print("\n--- MENU ---")
    print("1. Prime Number and Factors")
    print("2. Armstrong Number")
    print("3. Palindrome Number")
    print("4. GCD and LCM")
    print("5. Numeric Pyramid")
    print("6. Future Option")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input!")
        continue

    choice = int(choice)

    if choice == 0:
        print("Program Exited")
        break

    elif choice == 1:
        n = int(input("Enter a number: "))

        if n > 1:
            for i in range(2, n):
                if n % i == 0:
                    print("Not a Prime Number")
                    break
            else:
                print("Prime Number")
        else:
            print("Not a Prime Number")

        print("Prime Factors:")
        num = n
        for i in range(2, num + 1):
            while num % i == 0:
                print(i, end=" ")
                num = num // i
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        temp = n
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** len(str(n))
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

    elif choice == 3:
        n = input("Enter a number: ")

        if n == n[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome Number")

    elif choice == 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        if gcd != 0:
            lcm = abs(a * b) // gcd
        else:
            lcm = 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 5:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 6:
        pass

    else:
        print("Invalid Choice")
        continue
