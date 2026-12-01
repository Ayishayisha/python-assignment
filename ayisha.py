class Employee:
    def calculate_salary(self):
        pass
class PermanentEmployee(Employee):
    def calculate_salary(self):
        basic = 40000
        bonus = 10000
        return basic + bonus
class ContractEmployee(Employee):
    def calculate_salary(self):
        hours = 5
        rate = 9
        return hours * rate
class Intern(Employee):
    def calculate_salary(self):
        stipend = 5
        days = 2
        return stipend * days
e1 = PermanentEmployee()
e2 = ContractEmployee()
e3 = Intern()
print("Permanent Employee Salary:", e1.calculate_salary())
print("Contract Employee Salary:", e2.calculate_salary())
print("Intern Salary:", e3.calculate_salary())
