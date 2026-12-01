# Question 2 – Employee Salary Management (Inheritance)
# Create a parent class Employee with name and salary.
# Create a child class Manager with an additional department attribute.
# Requirements:
# 1. Use super() to call the parent constructor.
# 2. Create a display method.
# 3. Create a Manager object and display all details.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name: ", self.name)
        print("Salary:", self.salary)


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def show_details(self):
        self.display()
        print("Department: ", self.department)


m1 = Manager("Raj", 85000, "IT")
m1.show_details()
