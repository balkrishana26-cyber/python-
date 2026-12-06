
'''def greet(fx):
    def mfx():
        print("Good morning")
        fx()
        print("Have a nice day")
    return mfx

#@greet
def hello():
    print("Hello, World!")
greet(hello)()'''


'''def greet(fx):
    def mfx(*args, **kwargs):
        print("Good morning")
        fx(*args, **kwargs)
        print("Have a nice day")
    return mfx

#@greet
def hello():
    print("Hello, World!")
greet(hello)()

@greet
def add(a,b):
    print(a+b)
hello()
greet(add)(10,20)'''

import logging

logging.basicConfig(level=logging.INFO)
def log_function_call(fx):
    def decorated(*args, **kwargs):
        logging.info(f"Calling {fx.__name__} with args = {args} , kwargs = {kwargs}")
        result = fx(*args, **kwargs)
        logging.info(f"{fx.__name__} returned {result}")
        return result
    return decorated
@log_function_call
def my_function(a, b):
    return a + b

my_function(10, 20)
