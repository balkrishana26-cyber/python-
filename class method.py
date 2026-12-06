class Employee:
  company = "appple"
  def show(self):
    print(f"The name is {self.name} and company is {self.company}")
  @classmethod
  def changeCompany(cls,newCompany):
    cls.company = newCompany
e1 = Employee()
e1.name = "Harry"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)



class Employee:
  def __init__(self,name,salery):
    self.name = name 
    self.salery = salery

  @classmethod
  def fromStr(cls,string):
    return cls (string.split("-")[0], string.split("-")[1])

e1 = Employee("balak bhai",100000)
print(e1.name)
print(e1.salery)

string = "akshat bhai-1500000"
e2 = Employee.fromStr(string)
print(e2.name)
print(e2.salery)


# dir methods 

x = [1,2,3,4,5]
print(dir(x))
y = (1,2,3,4,5)
print(dir(y))
#help methods
#print(help(x))

#dict methods
d = {"name":"akshat","age":20}
print(d)
print(d.keys())
print(d.values())
print(d.items())





