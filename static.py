# class math:
#     def __init__(self,num):
#         self.num = num
    
#     def addtonum(self,n):
#         self.num = self.num +n

#     @staticmethod
#     def add(x,y):
#         return x+y
# a = math(110)
# print(a.num)
# a.addtonum(5)
# print(a.num)



#instance variable
class Employee:
     companyname = "Apple"
     def __init__(self, name):
       self.name = name
       self.raise_amount = 1.5
     def showDetails(self):
          return f"The name is {self.name} and company name is {self.companyname} and raise amount is {self.raise_amount}"
emp = Employee("Isha mam")
emp.raise_amount = 2.5
emp.companyname = "Google"
print(emp.showDetails())
emp1 = Employee("Isha mam")
print(emp1.showDetails())
print(emp.showDetails())
print(emp1.showDetails())
print(emp.companyname)