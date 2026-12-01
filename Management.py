# Question 4 – Employee Management (Static and Class Methods)
# Create an Employee class.
# Requirements:
# 1. Class variable company = "Google".
# 2. Instance method to display employee name.
# 3. Class method to change company name.
# 4. Static method to display a welcome message.
class Employee:
    company = "Google"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        print("Employee Name:", self.name)

    # Class method
    @classmethod
    def change_company(cls, name):
        cls.company = name

    # Static method
    @staticmethod
    def welcome():
        print("Welcome to Employee Management")


e1 = Employee("Rahul")

e1.display()

Employee.change_company("Microsoft")
print("Company:", Employee.company)

Employee.welcome()
