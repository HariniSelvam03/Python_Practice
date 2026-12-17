
class Person:
    def show(self):
        print("I am a person")

class Student(Person):
    def study(self):
        print("I am studying Python")

s1 = Student()

s1.show()
s1.study()
