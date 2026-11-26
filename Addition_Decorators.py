# Assignment 5

def display(operation):
    def decorator(func):
        def calculate(*args, **kwargs):
            result = func(*args, **kwargs)
            print("Operation:", operation)
            print("Result:", result)
            return result
        return calculate
    return decorator


@display("Addition")
def add(a, b):
    return a + b


x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

add(x, y)
