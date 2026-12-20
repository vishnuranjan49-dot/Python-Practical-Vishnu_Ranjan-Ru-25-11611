# Name: Vishnu Ranjan
# Roll Number (ERP): RU-25-11611
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting: str -> int
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Please enter a number >= {minimum}.")
            continue
        return value


def prime_factors_and_check():
    n = read_int("Enter a number (>= 2): ", 2)
    num = n
    factors = []
    d = 2
    while d * d <= num:
        while num % d == 0:
            factors.append(d)
            num //= d
        d += 1
    if num > 1:
        factors.append(num)
    print(f"Prime factors of {n}: {factors}")
    if len(factors) == 1:
        print(f"{n} is a PRIME number.")
    else:
        print(f"{n} is NOT a prime number.")


def armstrong_and_palindrome():
    n = read_int("Enter a number (>= 0): ", 0)
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    if total == n:
        print(f"{n} is an Armstrong number.")
    else:
        print(f"{n} is NOT an Armstrong number.")
    if digits == digits[::-1]:
        print(f"{n} is a Palindrome.")
    else:
        print(f"{n} is NOT a Palindrome.")


def gcd_lcm():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y != 0:
        x, y = y, x % y          # Euclid's algorithm using % operator
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD of {a} and {b} = {gcd}")
    print(f"LCM of {a} and {b} = {lcm}")


def pyramid():
    rows = read_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        line = " " * (rows - i)
        for j in range(1, i + 1):
            line += str(j) + " "
        print(line)


def future_option():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. Future option (coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid choice, try again.")
            continue                  # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                     # exit the menu
        elif choice == "1":
            prime_factors_and_check()
        elif choice == "2":
            armstrong_and_palindrome()
        elif choice == "3":
            gcd_lcm()
        elif choice == "4":
            pyramid()
        else:
            future_option()
            print("This option is not available yet.")


if __name__ == "__main__":
    main()
