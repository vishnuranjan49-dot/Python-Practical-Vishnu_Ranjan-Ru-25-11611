# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0          # global variable tracking total operations


def track():
    """Increase the global operations counter (global scope demo)."""
    global operations_count
    operations_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst):
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments and scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    """Default arguments demo."""
    track()
    local_msg = f"{greeting}, {name}{punctuation}"     # local variable
    return local_msg


def calculate_price(price, tax_percent=18, discount_percent=0):
    track()
    return price + price * tax_percent / 100 - price * discount_percent / 100


# ---------- (c) Data pipeline ----------
def pipeline(data):
    print("Original list     :", data)
    no_negatives = list(filter(lambda x: x >= 0, data))
    print("After removing negatives:", no_negatives)
    evens = list(filter(lambda x: x % 2 == 0, no_negatives))
    print("Even numbers      :", evens)
    discounted = list(map(lambda x: round(x * 0.9, 2), no_negatives))
    print("10% discounted    :", discounted)
    squared = list(map(lambda x: x ** 2, evens))
    print("Squares of evens  :", squared)


def read_list():
    raw = input("Enter numbers separated by spaces: ").split()
    try:
        return [int(x) for x in raw]
    except ValueError:
        print("Invalid list, using default sample.")
        return [5, -3, 8, -1, 12, 7, 4, -9, 10]


def read_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid number.")
        return None


def main():
    while True:
        print("\n===== FUNCTIONAL & RECURSIVE TOOLKIT =====")
        print("1. Fibonacci series")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default / keyword arguments & scope demo")
        print("6. Lambda / filter / map data pipeline")
        print("7. Show total operations executed")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            n = read_int("How many terms? ")
            if n is not None and n > 0:
                track()
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
        elif ch == "2":
            n = read_int("Enter number: ")
            if n is not None and n >= 0:
                track()
                print(f"{n}! = {factorial(n)}")
            else:
                print("Enter a non-negative integer.")
        elif ch == "3":
            track()
            print("Sum =", recursive_sum(read_list()))
        elif ch == "4":
            lst = sorted(read_list())
            t = read_int("Search for: ")
            if t is not None:
                track()
                idx = binary_search(lst, t, 0, len(lst) - 1)
                print("Sorted list:", lst)
                print(f"Found at index {idx}" if idx != -1 else "Not found")
        elif ch == "5":
            print(greet("Yash"))
            print(greet("Yash", "Good morning"))
            print(greet(name="Yash", punctuation="!!!", greeting="Welcome"))   # keyword args
            print("Price with default tax        :", calculate_price(1000))
            print("Price with 10% discount (kw)  :", calculate_price(1000, discount_percent=10))
            print("Operations so far (global)    :", operations_count)
        elif ch == "6":
            track()
            pipeline(read_list())
        elif ch == "7":
            print("Total operations executed:", operations_count)
        elif ch == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
