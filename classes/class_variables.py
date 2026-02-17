# Example 4: Class variable vs instance variable

class Employee:
    company_name = "TechCorp"  # Class variable

    def __init__(self, name):
        self.name = name  # Instance variable

emp1 = Employee("Alice")
emp2 = Employee("Bob")

print(emp1.company_name)
print(emp2.company_name)

Employee.company_name = "NewTechCorp"

print(emp1.company_name)
print(emp2.company_name)
