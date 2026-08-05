class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def is__passed(self):
        return self.marks > 40
s1=Student("Ravi",20)
s2=Student("Suresh",100)
print(s1.name, "is passed" if s1.is__passed() else "is not passed")
print(s2.name, "is passed" if s2.is__passed() else "is not passed")