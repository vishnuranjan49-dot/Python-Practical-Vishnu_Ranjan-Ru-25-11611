# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department} "
              f"| Role: {self.role()} | Salary: Rs. {self.calculate_salary():,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = 0.20 * base_salary        # 20% HRA
        self.da = 0.10 * base_salary         # 10% DA
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        factor = self.attendance_percent / 100
        return self.base_salary * factor

    def role(self):
        return "Intern"


def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative.")
        except ValueError:
            print("Invalid number.")


def add_employee(staff):
    print("\nType: 1) Full-Time  2) Part-Time  3) Intern")
    kind = input("Choice: ").strip()
    if kind not in ("1", "2", "3"):
        print("Invalid type.")
        return
    emp_id = input("Employee ID: ").strip()
    name = input("Name: ").strip()
    dept = input("Department: ").strip()
    if kind == "1":
        staff.append(FullTimeEmployee(emp_id, name, dept,
                                      read_float("Base salary: "), read_float("Bonus: ")))
    elif kind == "2":
        staff.append(PartTimeEmployee(emp_id, name, dept,
                                      read_float("Hourly rate: "), read_float("Hours worked: ")))
    else:
        staff.append(Intern(emp_id, name, dept,
                            read_float("Stipend: "), read_float("Attendance %: ")))
    print("Employee added.")


def payroll_report(staff):
    if not staff:
        print("No employees yet.")
        return
    print("\n" + "=" * 78)
    print("                      MONTHLY PAYROLL REPORT")
    print("=" * 78)
    total = 0
    for emp in staff:                  # polymorphism: same call, different behaviour
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 78)
    print(f"Total employees: {len(staff)}")
    print(f"Total monthly expenditure: Rs. {total:,.2f}")


def load_sample():
    return [
        FullTimeEmployee("F001", "Dr. Sharma", "Computer Science", 80000, 10000),
        FullTimeEmployee("F002", "Prof. Iyer", "Mathematics", 70000, 5000),
        PartTimeEmployee("P001", "Neha Verma", "Physics", 800, 60),
        PartTimeEmployee("P002", "Amit Das", "Chemistry", 700, 45),
        Intern("I001", "Rahul Jain", "Computer Science", 15000, 90),
        Intern("I002", "Sana Khan", "Library", 12000, 75),
    ]


def main():
    staff = []
    while True:
        print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
        print("1. Add employee")
        print("2. Load sample employees")
        print("3. Generate payroll report")
        print("0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            add_employee(staff)
        elif ch == "2":
            staff.extend(load_sample())
            print("Sample employees loaded.")
        elif ch == "3":
            payroll_report(staff)
        elif ch == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
