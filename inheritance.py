# # # class Employee:
# # #     def __init__ (self,name,id):
# # #         self.name = name
# # #         self.id = id

# # #     def showdetails(self):
# # #         print(f"Name is {self.name} and ID is {self.id}")

# # # e1 = Employee("John", 101)
# # # e1.showdetails()
# # # e2 = Employee("Isha Madam",7)
# # # e2.showdetails()



# # # class programmer(Employee):
# # #     def showLanguage(self):
# # #         print("The default programming language is Python")
# # # e3 = programmer("Isha Madam",7)
# # # e3.showdetails()
# # # e3.showLanguage()

# # from turtle import st


# # class student:
# #     def __init__ (self,name,rollno,marks):
# #         self.name = name
# #         self.rollno = rollno
# #         self.marks = marks

# #     def showdetails(self):
# #         print(f"The name os the student is {self.name} and roll number is {self.rollno} and marks are {self.marks}")
# # s1 = student("isha mam",44,97)
# # s1.showdetails()
# # class teacher(student):
# #     def showlanguage(self):
# #         print("the default language is English")
# # e4 = teacher("bk",96,89)
# # e4.showdetails()
# # e4.showlanguage()


# # class principle():
    
# #     def __init__(self,name,age):
# #         self.name = name
# #         self.age = age

# #     def showdetails(self):
# #         print(f"The name of the principle is {self.name} and age is {self.age}")
# # p = principle("Isha mam", 45)
# # p.showdetails()





# #single inheritance

# class animal:
#     def __init__(self,name,species):
#         self.name = name
#         self.species = species

#     def make_sound(self):
#         print("sound made by the animal")
# class dog(animal):
#     def __init__(self,name,species,breed):
#         animal.__init__(self,name,species = "DOG")
#         self.breed = breed

#     def make_sound(self):
#         print("Bark")

# d = dog("Tommy","Dog","Labrador")
# d.make_sound()

# a = animal("Leo","Lion")
# a.make_sound()

# class cat(animal):
#     def __init__(self,name,species,breed):
#         super().__init__(name,species = "Cat")
#         self.breed = breed

#     def make_sound(self):
#         print("Meow")

# c = cat("Whiskers","Cat","Persian")
# c.make_sound()


# #multiple inheritance



# class employee:
#     def __init__(self,name):
#         self.name = name
#     def show(self):
#         print(f"The name of the employee is {self.name}")

# class dancer:
#     def __init__(self,dance):
#         self.dance = dance
#     def show(self):
#         print(f"The dance style is {self.dance}")

# class danceremployee(employee,dancer):
#     def __init__(self,name,dance):
#         self.dance = dance
#         self.name = name

# o = danceremployee("Isha Madam","Bharatanatyam")
# o.show()
# print(danceremployee.mro())   # Method Resolution Order



#Multilevel inheritance
# class Animal:
#     def __init__(self,name,species):
#         self.name = name
#         self.species = species
#     def show_details(self):
#         print(f"The name of the animal is {self.name} and species is {self.species}")
# class Dog(Animal):
#     def __init__(self,name,breed):
#         Animal.__init__(self,name,species = "Dog")
#         self.breed = breed
#     def show_details(self):
#         Animal.show_details(self)
#         print(f"The breed of the dog is {self.breed}")

# class GoldenRetriver(Dog):
#     def __init__(self,name,color):
#         Dog.__init__(self,name,breed = "Golden Retriever")
#         self.color = color
#     def show_details(self):
#         Dog.show_details(self)
#         print(f"The color of the dog is {self.color}")


# o = GoldenRetriver("Tommy","Golden")
# o.show_details()

# p = Dog("Max","Labrador")
# p.show_details()

# print("Method Resolution Order:", GoldenRetriver.mro())




# #Multilevel inheritance



# class Employee:
#     def __init__(self,name,id):
#         self.name = name
#         self.id = id
#     def showdetails(self):
#         print(f"the name of the employee is {self.name} and id is {self.id}")

# class programmer(Employee):
#     def __init__(self,name,id,language):
#         Employee.__init__(self,name ,id = 63)
#         self.language = language

#     def showdetails(self):
#         Employee.showdetails(self)
#         print(f"The programming language is {self.language}")

# class dancer(programmer):
#     def __init__(self,name,id,language,dance):
#         programmer.__init__(self,name,id,language)
#         self.dance = dance

#     def showdetails(self):
#         programmer.showdetails(self)
#         print(f"The dance style is {self.dance}")

# p = dancer("Isha Madam",63,"Python","Bharatanatyam")
# p.showdetails()



## #Hybrid inheritance
class animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species

    def showdetails(self):
        print(f"The name of the animal is {self.name} and species is {self.species}")
class dog(animal):
    def __init__(self,name,breed):
        animal.__init__(self,name,species = "Dog")
        self.breed = breed

    def showdetails(self):
        animal.showdetails(self)
        print(f"The breed of the dog is {self.breed}")
class cat(animal):  
    def __init__(self,name,breed):
        animal.__init__(self,name,species = "Cat")
        self.breed = breed

    def showdetails(self):
        animal.showdetails(self)
        print(f"The breed of the cat is {self.breed}")
class pet(dog,cat):
    def __init__(self,name,breed,owner):
        dog.__init__(self,name,breed)
        self.owner = owner

    def showdetails(self):
        dog.showdetails(self)
        print(f"The owner of the pet is {self.owner}")
a = pet("Akshat","Labrador","akshats dad")
a.showdetails()
print("Method Resolution Order:", pet.mro())

#hierarchical inheritance

class employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id

    def showdetails(self):
        print(f"The name of the employee is {self.name} and id is {self.id}")

class programmer(employee):
    def __init__(self,name,id,language):
        employee.__init__(self,name,id)
        self.language = language

    def showdetails(self):
        employee.showdetails(self)
        print(f"The programming language is {self.language}")
class dancer(employee):
    def __init__(self,name,id,dance):
        employee.__init__(self,name,id)
        self.dance = dance

    def showdetails(self):
        employee.showdetails(self)
        print(f"The dance style is {self.dance}")

class singer(employee):
    def __init__(self,name,id,song):
        employee.__init__(self,name,id)
        self.song = song

    def showdetails(self):
        employee.showdetails(self)
        print(f"The song is {self.song}")


e1 = programmer("Isha Madam",63,"Python")
e1.showdetails()

e2 = dancer("Isha Madam",63,"Bharatanatyam")
e2.showdetails()

e3 = singer("Isha Madam",63,"Shape of You")
e3.showdetails()
