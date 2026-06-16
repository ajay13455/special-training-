# class Women:
#     def women(self):
#         print("Someones Mom")

# class Employe:
#     def women(self):
#         print("she is a employee")

# class Driver:
#     def women (self):
#         print("she is driving a car")

# # this is type of overloading        

# d= Women()
# d.women()


# AND NOW OVER-RIDING

class Women():
    def women(self):
        print("someones mom")

class Employee(Women):
    def women(self):
        print("she is a employee")

E = Employee()
E.women()
        