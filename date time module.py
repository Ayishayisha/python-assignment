import datetime
dob = input("Enter your date of birth (DD-MM-YYYY): ")
dob = datetime.datetime.strptime(dob, "%d-%m-%Y").date()
today = datetime.date.today()
age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age = age - 1
print("Date of birth:", dob)
print("Your age:", age, "years")
