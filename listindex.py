students = ["juvai,raya,isha,afshee,afi"]
try:  
    index = int(input("enter index number(0-4):"))  
    print("student name:",students[index])
except IndexError:   
    print("error:invalid index!")
except ValueError: 
     print("error:please enter a valid number!")

