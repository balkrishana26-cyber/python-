def factorial(n):
   # '''take in a number n, returns the factorial of n'''
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))
# print(factorial.__doc__)
print(factorial(4))
print(factorial(3))
#5*factorial(4) = 5*24 = 120
#5* 4*factorial(3) = 5* 4*6 = 120
#5* 4* 3*factorial(2) = 5* 4* 3* 2 = 120
#5* 4* 3* 2*factorial(1) = 5* 4* 3* 2* 1 = 120
#5* 4* 3* 2* 1*factorial(0) = 5* 4* 3* 2* 1* 1 = 120

#fibonacci series
def fibonacci(n):
    if n ==0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
print(fibonacci(0))
print(fibonacci(9))
print(fibonacci(5))

def factorial(n):
    if n == 0 or n == 1:
       return 1
    else:
       return n * factorial(n-1)
print(factorial(4));
print(factorial(5));
print(factorial(10));