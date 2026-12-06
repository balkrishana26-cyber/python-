'''
s = {1,2,3,4,4,7,26854,5,6,7,8,9,0}
print(s,type(s))

collage = set()
print(type(collage))

info = {"carla",14,45,45,False,5.3}
print("info")

for value in info:
    print(value)
for value in 5.3,False,45,14,"carla":
    print(value)
    '''
city1 = {"delhi","mumbai","kolkata","karnataka"}
city2 = {"kolkata","chennai","bangalore","mumbai"}
cities = city1.remove("delhi")
print(cities)

'''
s = {1,2,3,4,4,7,26854,5,6,7,8,9,0}
print(s,type(s))

collage = set()
print(type(collage))

info = {"carla",14,45,45,False,5.3}
print("info")

for value in info:
    print(value)
for value in 5.3,False,45,14,"carla":
    print(value)
    '''

'''set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))
set1.update(set2)
print(set1) '''

'''city1 = {"delhi","mumbai","kolkata","karnataka"}
city2 = {"kolkata","chennai","bangalore","mumbai"}
'''
'''
city4 =city1.union(city2)
print(city4)
city3 = city1.intersection(city2)
print(city3)
city = city1 | city2
print(city)
city1.union(city2)
print(city1,city2)
city1.intersection_update(city2)
print(city1)
cities = city1.symmetric_difference(city2)
print(cities)'''
'''
city5 = city1.difference(city2)
print(city5)'''
'''
city1 = {"delhi","mumbai","kolkata","karnataka"}
city2 = {"kolkata","chennai","bangalore","mumbai"}
print(city1.remove("delhi"))
cities = city1.difference(city2)
print(cities)
print(city1.intersection(city2))
print(city1.intersection_update(city2))
print(city1.isdisjoint(city2))
print(city1.issuperset(city2))
print(city1.issubset(city2))
cities = city1.add("hyderabad")
print(cities)
print(city1.pop())
del city1
print(city1)
'''
doc = {"cabul","babul","hallo"}
if "cabul" in doc:
    print("cabul is present in doc")
else:
    print("cabul is not present in the doc")
