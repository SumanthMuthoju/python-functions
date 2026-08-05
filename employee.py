class Employee:
    company_name = "TechCorp"   # Class attribute (shared by all)

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name
emp1 = Employee("Sumanth")
emp2 = Employee("Ravi")
print(emp1.name,"-",emp1.company_name)
print(emp2.name,"-",emp2.company_name)
Employee.change_company("Cv corp")
print("After changes")
print(emp1.name,"-",emp1.company_name)
print(emp2.name,"-",emp2.company_name)
