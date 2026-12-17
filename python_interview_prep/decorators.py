"""it adds the addtional functionality to the function without change the code of function by just
adding extra work or feature."""
def my_decorator(func):
    def wrapper():
        print("Starting")
        func()
        print("Completed")
    return wrapper
@my_decorator
def greet():
    print("Hello Teja")
greet()