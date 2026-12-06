'''class person:
    name = "bala"
    occupation = "non ethical hacker"
    networth = 50
    def info(self):
        print(f"{self.name} is a {self.occupation}")
        print(a.name,a.occupation,a.networth)

a.name = "balak"
print(a.name)'''

'''a = person()
b = person()
c = person()
a.name = "balak"
a.occupation = "ethical hacker"
b.name = "cringe"
b.occupation = "Ias officar"
a.info()
b.info()
c.info()'''

#constructor in python

class person:

    def __init__(self ,n ,o):
        print("Hey i am a person")
        self.name = n
        self.occ = o

    def info(self):
        print(f"{self.name}  is a{self.occ}")

a = person("Harry","person(n, o)")
b = person("Divya","hr")
a.info
b.info

