class Book:
    total=0
    def __init__(self, t,a):
        self.title=t
        self.author=a
        Book.total+=1
    @staticmethod
    def is_valid(t):
        return len(t)>3
    @classmethod
    def from_string(cls, book_string):
        t,a = book_string.split("-")
        if cls.is_valid(t):
            b=Book(t,a)
            return b
        else:
            print("Invalid title")
b1=Book("The Book","Marx")
b2=Book("Happy Book","Sumanth")
print(b1.title)
print(b1.author)
print(b2.title," Author is ",b2.author)


