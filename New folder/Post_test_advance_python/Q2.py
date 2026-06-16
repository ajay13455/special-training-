class Person:
    def walk(self):
        print("Person can walk")

    def talk(self):
        print("Person can talk")

class Teacher(Person):
    def teach(self):
        print("Teacher teaches students")

class Student(Person):
    def study(self):
        print("student studies in school")

teacher = Teacher()   
teacher.walk()
teacher.talk()
teacher.teach()

student = Student()
student.walk()
student.talk()
student.study()
