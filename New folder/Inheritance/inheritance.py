# Simple Inheritance 

# class Father:
#     def property(self):
#         print("Father owns flat")

# class Son(Father):
#     def bike(self):
#         print("son owns bike")

# s = Son()
# s.bike()
# s.property()


# Multipe Inheritance 

# class Father:
#     def property(self):
#         print("Father owns flat")


# class Mother:
#     def property(self):
#         print("Mother cooks food ")        

# class Son(Father,Mother):
#     def study(self):
#         print("child studies well")

# c = Son()
# c.study()
# c.property()


# Multilevel Inheritance

# class Grandfather:
#     def money(self):
#         print("Grandfather own 10000 money")

# class Father(Grandfather):
#     def car(self):
#         print("Own BMW car ")   

# class Son(Father):
#     def bike(self):
#         print("Ninnja bike")             


# s= Son()
# s.money()


# Hierarchical Inheritance

# class Father:
#     def money(self):
#         print("Father own 10000 money")

# class Daughter(Father):
#     def car(self):
#         print("Own BMW car ")   

# class Son(Father):
#     def bike(self):
#         print("Ninnja bike")             


# s= Son()
# s.money()

# Hybrid Inheritance


class Father:
    def money(self):
        print("Father own 10000 money")

class Daughter(Father):
    def car(self):
        print("Own BMW car ")   

class Son(Father):
    def bike(self):
        print("Ninnja bike")    

class kid(Daughter):
    def study(self):
        print("child studies well")                 


s= Son()
s.money()

