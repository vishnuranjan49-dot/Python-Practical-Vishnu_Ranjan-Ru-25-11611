# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics


def get_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def read_students():
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
            print("Enter a positive number.")
        except ValueError:
            print("Invalid number.")

    students = []
    for i in range(n):
        print(f"\n--- Student {i + 1} ---")
        roll = input("Roll no: ").strip()
        name = input("Name: ").strip()
        marks = []
        for s in range(1, 5):
            while True:
                try:
                    m = float(input(f"Marks in subject {s} (0-100): "))
                    if 0 <= m <= 100:
                        marks.append(m)
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Invalid marks.")
        students.append((roll, name, tuple(marks)))
    return tuple(students)       # nested tuple of tuples


def sample_students():
    return (
        ("101", "Aarav", (88, 92, 79, 85)),
        ("102", "Diya", (95, 91, 97, 93)),
        ("103", "Kabir", (45, 38, 52, 60)),
        ("104", "Meera", (72, 68, 80, 75)),
        ("105", "Rohan", (30, 25, 41, 36)),
    )


def main():
    print("1. Enter student data manually")
    print("2. Use sample data")
    choice = input("Choice (1/2): ").strip()
    students = read_students() if choice == "1" else sample_students()

    results = []                  # (roll, name, total, pct, grade, marks)
    for roll, name, (m1, m2, m3, m4) in students:     # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results.append((roll, name, total, pct, get_grade(pct), (m1, m2, m3, m4)))

    print("\n" + "=" * 62)
    print(f"{'Roll':<8}{'Name':<14}{'Total':>8}{'Percent':>10}{'Grade':>8}")
    print("=" * 62)
    for roll, name, total, pct, grade, _ in results:
        print(f"{roll:<8}{name:<14}{total:>8.1f}{pct:>9.2f}%{grade:>8}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass Topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest Scorer: {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        total = 0
        for r in results:
            total += r[5][s]
        print(f"  Subject {s + 1}: {total / len(results):.2f}")

    pass_all = 0
    for r in results:
        if all(m >= 40 for m in r[5]):
            pass_all += 1
    print(f"\nStudents passing all subjects (>=40 each): {pass_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
