from functools import wraps
def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function is starting")
        func(*args, **kwargs)
        print("Function is finished")
    return wrapper
@my_decorator
def greet():
    print("Hello")
greet()
#functools.wraps
def my_decorator(func):
    def wrapper():
        print("Running")
        func()
    return wrapper
@my_decorator
def hello():
    pass
print(hello.__name__)
hello()

