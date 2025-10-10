def my_decorator(func):
    def wrapper():
        print("✨ Before the function runs")
        func()
        print("✅ After the function runs")
    return wrapper


def greet():
    print("Hello, Disha!")

decorated_greet = my_decorator(greet)
decorated_greet()


@my_decorator
def greet():
    print("Hello, Disha!")

greet()


import time

def timer(func):
    def wrapper():
        print("start")
        start = time.time()
        func()
        end = time.time()
        print("End")
        print(f"⏰ Function took {end - start:.4f} seconds")
    return wrapper

@timer
def say_hello():
    time.sleep(4)
    print("Hello, Disha!")

say_hello()


def smart_divide(func):
    def wrapper(a, b):
        if b == 0:
            print("❌ Cannot divide by zero!")
            return
        return func(a, b)
    return wrapper

@smart_divide
def divide(a, b):
    print(a / b)

divide(10, 2)
divide(10, 0)


def star(func):
    def wrapper():
        print("⭐" * 10)
        func()
        print("⭐" * 10)
    return wrapper

def exclaim(func):
    def wrapper():
        print("❗" * 5)
        func()
        print("❗" * 5)
    return wrapper

@star
@exclaim
def greet():
    print("Hello, Disha!")

greet()
