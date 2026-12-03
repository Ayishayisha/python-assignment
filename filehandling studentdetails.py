name = input("Enter student name: ")
age = input("Enter age: ")
course = input("Enter course: ")

with open("student.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Age: " + age + "\n")
    file.write("Course: " + course + "\n")

with open("student.txt", "r") as file:
    print("\nStudent Details:")
    print(file.read())
