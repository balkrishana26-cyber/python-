def cube(x):
    return x**3
l=[2,4,5,8,6,2,5]
newl = list(map (cube,l))
print(newl)

l=[2,4,5,8,6,2,5]
newl = list(map(lambda x:x**2,l))
print(newl)

tup=(1,2,3,4,5)
newtup = tuple(map(lambda x:x**4,tup))
print(newtup)
z=newtup + (9,4)
print(z)
print(z.count(4))




#is exact location of object in memory

a=4
b=4
print(a is b)
print(a==b)

#this wil not work on mutable things like list

c=[4]
d=[4]
print(c is d)#ex

e=(4)
f=(4)
print(e is f)#ex
