"""Create a custom iterator that takes list of numbers and returns the current highest."""
class highest():
    def __init__(self,l):
        self.l=l
        self.index=0
        self.m=l[0]
    def  __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.l):
            index=self.index
            self.index+=1
            if self.l[index] > self.m:
                self.m=self.l[index]
            return self.m
        else:
            raise StopIteration
h=highest([2,3,2,1,5,4])
for i in h:
    print(i)

