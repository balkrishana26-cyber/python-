marks = [85, 90, 78, 92, 88,55,66,74]
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(marks[-2])
print(marks[-1])

if 85 in marks:
    print("yes")
else:
    print("no")

    #same things applies for strings as well
#if "hello" in "hello world":
 #   print("yes")

print(marks) 
print(marks[0:3]) #slicing
print(marks[1:8])
print(marks[0:8:2]) #slicing with step
lst = [i for i in range(4)]
print(lst)
lst = [i*i for i in range(4)]
print(lst)
lst = [i*i for i in range(10) if i%2==0]
print(lst)


numbers = [1,2,5,4,36,63,45,4,7,89,63,45,4,7,89,63,45,4,7,89,63,45,4,7,89]
print(type(numbers))
print(numbers[0])
print(numbers[0:15])
print(numbers[0:15:2])
print(numbers[-1])
if 89 in numbers:
    print("this is the special number!")
elif 100 in numbers:
    print("this is the special number!")
else:
    print("this is not the special number!")
print(len(numbers))
print(numbers)

lst = [i+1 for i in range(5)]
print(lst)
lst = [i for i in range(6) if i%2 == 0]
print (lst)


#method of list
l = [1,2,3,4,5]
print(l)
l.append(6)
print(l)
l.sort()
print(l)
l.reverse()
print(l)
l.index(3)
print(l.index(3))

m = l.copy()
m[0] = 0
print(l)
l.insert(1 , 899)
print(l)

#extend method
m = [100,200,300,4200,630,100]
l.extend(m)
print(l)
k = l + m
print(k)