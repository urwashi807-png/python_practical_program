# Functional Data Pipeline & Recursive Toolkit

operations = 0


# Recursive Fibonacci

def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum

def recursive_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive Binary Search

def binary_search(arr, low, high, target):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] > target:
        return binary_search(arr, low, mid - 1, target)

    else:
        return binary_search(arr, mid + 1, high, target)


# Default Arguments

def student(name, course="Python"):

    print("Name:", name)
    print("Course:", course)


# Keyword Arguments

def employee(name, salary):

    print("Employee:", name)
    print("Salary:", salary)


# Local and Global Scope

def calculate():

    global operations

    local_value = 100

    operations += 1

    print("Local Variable:", local_value)
    print("Total Operations:", operations)


# Data Transformation Pipeline

def data_pipeline(numbers):

    print("\nOriginal List:", numbers)

    # Remove negative numbers

    positive = list(filter(lambda x: x >= 0, numbers))

    print("Positive Numbers:", positive)

    # Extract even numbers

    even = list(filter(lambda x: x % 2 == 0, positive))

    print("Even Numbers:", even)

    # Square numbers

    squared = list(map(lambda x: x ** 2, even))

    print("Squared Numbers:", squared)

    # Discount calculation (10%)

    discounted = list(map(lambda x: x * 0.90, even))

    print("After 10% Discount:", discounted)


# Main Menu

while True:

    print("\n===== RECURSIVE TOOLKIT MENU =====")

    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Exit")

    try:

        choice = int(input("Enter your choice: "))

    except ValueError:

        print("Invalid Input!")
        continue

    if choice == 1:

        n = int(input("Enter number of terms: "))

        for i in range(n):

            print(fibonacci(i), end=" ")

        print()

        operations += 1

    elif choice == 2:

        n = int(input("Enter number: "))

        if n < 0:

            print("Factorial not possible!")

        else:

            print("Factorial:", factorial(n))

        operations += 1

    elif choice == 3:

        numbers = list(map(int, input(
            "Enter numbers separated by space: "
        ).split()))

        print("Sum:", recursive_sum(numbers))

        operations += 1

    elif choice == 4:

        arr = list(map(int, input(
            "Enter sorted numbers: "
        ).split()))

        target = int(input("Enter target: "))

        result = binary_search(
            arr, 0, len(arr) - 1, target
        )

        if result != -1:

            print("Element Found at Index:", result)

        else:

            print("Element Not Found!")

        operations += 1

    elif choice == 5:

        student("Urwashi")
        student("Anu", "Java")

        operations += 1

    elif choice == 6:

        employee(salary=25000, name="Urwashi")

        operations += 1

    elif choice == 7:

        calculate()

    elif choice == 8:

        numbers = list(map(int, input(
            "Enter numbers separated by space: "
        ).split()))

        data_pipeline(numbers)

        operations += 1

    elif choice == 9:

        print("Total Operations Executed:", operations)
        print("Program Exited Successfully!")
        break

    else:

        print("Invalid Choice!")