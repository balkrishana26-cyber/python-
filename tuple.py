tup = (2,4,7,"green")
print(type(tup),tup)
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(len(tup))
if 4 in tup:
    print("yes")
else:
    print("no")
tup2 = tup[1:4]
print(tup2)
 
print(tup[1:8:2])
tup = [i*i for i in range(5)]
print(tup)
print(type(tup))
countries = ("russia","italy","ukraine","india")
print (countries)
temp = list(countries)
temp.pop(3)
temp[2] = "iran"
countries = tuple(temp)
print(countries)

countries = ("russia","italy","ukraine","india")
countries2 = ("vietnam","china","pakisthan","kabristhan")

south = countries + countries2
print(south)

tuple1 = (1,3,5,8,7,5,4,3,2,2,21,3,5,3,4,5,6,7,8,9,0)
res = tuple1.count(5)
print(res)
res = tuple1.index(3,4,8)
print(res)
res = len(tuple1)
print(res)