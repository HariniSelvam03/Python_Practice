from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int

s1 = Student("Harini", 21)

print(s1.name)
print(s1.age)