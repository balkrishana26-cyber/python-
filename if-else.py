from numpy import short


appleprice = 210
budget = 200
if( appleprice <= budget ):
    print("alexa ,add 1 kg apple to the cart.")
else:
    print("alexa ,do not add apple in the cart.")







#else stament n looping
for i in range(6):
    print(i)
    if i==4:
        break
else:
    print("sorry there is no i ")

i = 0
while i <7:
    print(i)
    i = i + 1
else:
    print("sorry there is no i ")

for x in range(5):
    print("iteration no {} in for loop".format(x+1))
else:
    print("else block in loop ")
print("out of loop ")





#short hand if else
a = 10
b = 100
print("A") if a>b else print("=") if a == b else print("B")

c = 9 if a>b else 0
print(c)


'''
a = 10
b = 100
print("A") if a>b else print("=") if a == b else print("B")

c = 9 if a>b else 0
print(c)
'''
'''
while True:
    a = int(input("Enter a value between 1 to 10"))
    if a<2 or a>9:
        print("the value should be between 2 and 10")
    else:
        break
'''

a = 20 
b = 100
print(a*b) if a<5 else print(b/a) if a == b else print(a+b)