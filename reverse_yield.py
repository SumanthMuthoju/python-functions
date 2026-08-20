def reverse_yield(text):
    for i in range(len(text),-1,-1):
        yield i
x=reverse_yield("Sumanth")
print(next(x))
print(next(x))
