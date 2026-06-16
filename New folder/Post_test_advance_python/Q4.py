class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter your name:")
    age = int(input("Enter your age:"))
    marks = int(input("Enter your marks:"))

    if age<15 or age>30:
        raise InvalidAgeError("Invalid age")
    
    if marks<0 or marks>100:
        raise InvalidMarksError("enter correct marks")
    
    print("Student registration successful")

except InvalidAgeError as ae:
    print("InvalidAgeError:", ae)

except InvalidMarksError as me:
    print("InvalidMarksError:",me)

finally:
    print("Registration process completed")


    
