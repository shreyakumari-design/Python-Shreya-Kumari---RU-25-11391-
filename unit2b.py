
operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)


# Recursive list sum
def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive binary search
def binary_search(arr, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] > target:
        return binary_search(arr, target, low, mid-1)

    else:
        return binary_search(arr, target, mid+1, high)


# Default and keyword arguments
def add(a, b=10):
    global operations
    operations += 1
    return a + b


while True:

    print("\n--- FUNCTIONAL TOOLKIT ---")
    print("1. Fibonacci")
    print("2. Recursive List Sum")
    print("3. Binary Search")
    print("4. Lambda, Map and Filter")
    print("5. Addition")
    print("6. Global Operations")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "0":
        break

    elif choice == "1":
        n = int(input("Enter number of terms: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "2":
        numbers = list(map(int, input("Enter numbers: ").split()))

        print("Sum:", recursive_sum(numbers))

    elif choice == "3":
        arr = list(map(int, input("Enter sorted numbers: ").split()))

        target = int(input("Enter target: "))

        result = binary_search(arr, target, 0, len(arr)-1)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

    elif choice == "4":

        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        positive = list(filter(lambda x: x >= 0, numbers))

        # Square each number
        squared = list(map(lambda x: x ** 2, positive))

        print("Original:", numbers)
        print("Positive:", positive)
        print("Squared:", squared)

    elif choice == "5":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        print("Sum:", add(a, b))

    elif choice == "6":
        print("Total operations:", operations)

    else:
        print("Invalid choice")
