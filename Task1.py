
# ==========================================
# WEEK 1 ASSESSMENT
# Task 1: Python Core, OOP and Errors
# ==========================================


# 1. FUNCTION: bonus() using *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):

    result = salary * rate + sum(extras)

    # Apply cap if provided
    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


# 2. CUSTOM EXCEPTION

class InvalidSalaryError(Exception):
    pass


# 3. EMPLOYEE CLASS

class Employee:

    def __init__(self, name, salary):

        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 4. MANAGER CLASS (INHERITANCE)

class Manager(Employee):

    def __init__(self, name, salary, team_size):

        super().__init__(name, salary)

        self.team_size = team_size

    # Override parent method
    def get_details(self):

        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# Testing OOP

emp = Employee("Arun", 30000)

print(emp.get_details())
print("Annual Salary:", emp.annual_salary())

manager = Manager("Priya", 80000, 5)

print(manager.get_details())


# 5. EXCEPTION HANDLING: try, except, finally

try:

    employee = Employee("Test", -500)

except InvalidSalaryError as e:

    print("Error:", e)

finally:

    print("Transaction finished")


# 6. EMPLOYEE DATA

employees = [
    {"id": 1, "name": "Arun", "department": "Sales",
     "salary": 30000, "city": "Chennai"},

    {"id": 2, "name": "Priya", "department": "HR",
     "salary": 45000, "city": "Chennai"},

    {"id": 3, "name": "Rahul", "department": "IT",
     "salary": 60000, "city": "Bangalore"},

    {"id": 4, "name": "Divya", "department": "IT",
     "salary": 75000, "city": "Chennai"},

    {"id": 5, "name": "Karthik", "department": "Finance",
     "salary": 90000, "city": "Mumbai"},

    {"id": 6, "name": "Meena", "department": "Sales",
     "salary": 52000, "city": "Bangalore"},

    {"id": 7, "name": "Suresh", "department": "IT",
     "salary": 68000, "city": "Chennai"},

    {"id": 8, "name": "Anitha", "department": "HR",
     "salary": 48000, "city": "Mumbai"}
]


# 7. LIST COMPREHENSION
# Employees earning above 50000

above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)


# 8. MAP AND LAMBDA
# Add 10% salary raise

salaries = list(
    map(
        lambda emp: emp["salary"] * 1.10,
        employees
    )
)

print("Salary after 10% raise:", salaries)


# 9. FILTER
# Keep Chennai employees

chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

chennai_names = [
    emp["name"] for emp in chennai_employees
]

print("Chennai:", chennai_names)


# 10. FOR LOOP WITH CONTINUE AND BREAK

salaries = [30000, 0, 45000, 60000, 75000, 90000, 52000]

print("Loop results:")

for salary in salaries:

    # Skip zero salary
    if salary == 0:
        continue

    print(salary)

    # Stop after first salary above 85000
    if salary > 85000:
        break
