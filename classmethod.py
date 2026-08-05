class Books:
    total_books = 0
    def __init__(self, name, author):
        self.name=name
        self.author=author
        Books.total_books+=1
    @classmethod
    def creation(cls,author,name):
        if(len(name)>=5):
            return cls(name,author)
        else:
            print("Title is too short")
    @classmethod
    def update(cls,nt):
        cls.total_books=nt
        print(f"total_books: {cls.total_books}")
cls=Books
b1=Books.creation("The Author's pov","Author")
b1.update(50)


