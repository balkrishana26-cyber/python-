x=10 # global variable
def my_function():
    global x # to use the global variable inside the function
    x = 5 # 
    y=4 #local variable
    print(y) # prints 4

my_function()
print(x) # prints 5
    