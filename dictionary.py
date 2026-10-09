'''
dict = {
    "name": "balak bhai",
    "age": 20,
    "class": "bsc it"
}
print(dict["name"])
'''

'''
print(info['name'])
print(info['age'])
print(info['eligible'])
print(info.get('name2'))

for key in info.keys():
    print(f"{key}: {info[key]}")
'''
info = {'name': 'bkj', 'age': 25, 'eligible': 'true'}
print(info.items())
for key,value in info.items():
    print(f"the value corresponding to the key {key} is {value}")

ep1 = {122: 45,123:87,145:87,696:79,789:97}
ep2 = {222:78,566:94}

ep1.update(ep2)
print(ep1)
ep1.clear()
print(ep1)
ep1.pop(122)
print(ep1)
ep1.popitem()
print(ep1)
del ep1[122]
print(ep1)

