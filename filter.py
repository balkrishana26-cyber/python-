def filter_function(a):
    return a>4

l=[2,4,5,8,6,2,5]

newl=list(filter(filter_function,l))
print(newl)


#reduce function

from functools import reduce
import numbers
import re
numbers = [6,79,556,3,620,5]

sum=reduce(lambda x,y:x+y,numbers)
print(sum)


def mysum(x,y):
    return x+y
sum = reduce(mysum,numbers)
print(sum)