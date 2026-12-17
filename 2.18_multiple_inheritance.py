
class Father:
    def driving(self):
        print("Father knows driving")

class Mother:
    def cooking(self):
        print("Mother knows cooking")

class Child(Father, Mother):
    pass

c = Child()
c.driving()
c.cooking()
