class Student:
    def __intit__(self,i,n,m):
        self.Id=i
        self.Name=n
        self.Marks=m
    def __gt__(self,other):
        return self.Marks>other.Marks
    def __lt__(self,other):
        return self.Marks<other.Marks
    def __eq__(self,other):
        return self.Marks==other.Marks
    def __hash__(self):
        return hash(self.Id)
    def __repr__(self):
        return self.Name
s1=Student(name="Sai",m=95,i=25)
s2=Student(name="Sumanth",m=90,i=15)
s3=Student(name="Hi",m=97,i=1)
s={s1,s2,s3}
print(s1)
