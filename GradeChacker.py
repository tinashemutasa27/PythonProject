def check_grade ():
    marks = int(input("Enter your marks:"))

    if marks>=75:
       print (f"Your grade is A")
    elif marks>= 65:
         print(f"Your grade is B")
    elif marks >= 50:
         print(f"Your grade ids C")
    else:
         print (f"Your grade is F")

check_grade()