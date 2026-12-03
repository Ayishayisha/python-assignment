employees = []
name = input("enter your name:")
age = input("enter your age:")
salary = input("enter your salary:")
employees.append([name,age,salary])
print("employee append")
print("employee details:",employees)
name = input("enter new name:")
employees[0][0] = name
print("employee updated")
employees.pop(0)
print("employee deleted")
