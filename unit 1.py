import math

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a prime number.")
        else:
            is_prime = True

            for i in range(2, n):
                if n % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(n, "is a Prime Number")
            else:
                print(n, "is Not a Prime Number")

        print("Prime Factors:")

        temp = abs(n)
        factor = 2

        while temp > 1:
            if temp % factor == 0:
                print(factor, end=" ")
                temp //= factor
            else:
                factor += 1

        print()

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong Check
        digits = str(n)
        power = len(digits)

        total = sum(int(digit) ** power for digit in digits)

        if total == n and n >= 0:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome Check
        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        if a != 0 and b != 0:
            lcm = abs(a * b) // gcd
        else:
            lcm = 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid choice! Try again.")
        continue