import functools
import re
import time
@functools.lru_cache(maxsize=None)
def fx(n):
    time.sleep(5)
    return n*5
add = lambda x,y: x+y
time.sleep(5)
print(add(9,7))
print("Added 9 and 7")
print(add(9,7))
print(add(9,7))
print(add(9,7))

print(fx(20))
print("done for 20")
print(fx(6))
print("done for 6")
print(fx(2))
print("done for 2")

print(fx(20))
print("done for 20")
print(fx(6))
print("done for 6")
print(fx(2))
print("done for 2")