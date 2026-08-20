def num(n):
    for i in range(n):
        yield i
x=num(25)
print(next(x))
print(next(x))
print(next(x))