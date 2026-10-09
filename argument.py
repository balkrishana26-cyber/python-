#default arguments function 
def average(a = 9, b = 10):
    print("the average is ", (a + b)/2)
average(1 , 5)
#this printed the default value that is known as default argument functions


def name(fname ,mname = "kumar" ,lname ="jaiswal"):
    print("hello" , fname,mname,lname)

name("chhotu" , "balak")
#by default
#keyword arguments
def average(a,b):
    print("the average is ", (a + b)/2)
average( b=1 ,  a = 5)
#required arguments
def average(a , b ,c = 1):
    print("the average is ", ( a + b + c )/2)
average(1 , 5)


def average (fname,mname,lname):
    print("Hello" , fname,mname,lname)
name("peter","quill")



#variable length argument
def average(*numbers):
  print(type(numbers))
  sum = 0
  for i in numbers:
      sum = sum + i
  print("Average is ", sum / len(numbers))
average(7,5,4,3,3)

def name(**name):
    print(type(name))
    print("Hello,",name["fname"],name["mname"],name["lname"])
name(mname = "buchanan",lname = "barnes",fname = "james")

