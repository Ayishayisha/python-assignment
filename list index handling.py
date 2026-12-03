students = ["juvai", "raya", "isha", "afshee", "afi"]
try:
    index = int(input("Enter index number (0-4): "))
    print("Student name:", students[index])
except IndexError:
    print("Error: Invalid index!")
except ValueError:
    print("Error: Please enter a valid number!")
