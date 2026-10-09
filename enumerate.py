
marks = [54,45,78,56,23,56,2,62,62,56,25,2,66,22,66]
'''
index = 0
for mark in marks:
    print(mark)
    if (index == 4):
        print("awesome balak bhai")
    index +=1
    '''
for index, mark in enumerate(marks):
    print(mark)
    if (index == 4):
        print("awesome balak bhai")
for index, mark in enumerate(marks, start=1):
    print(mark)
    if (index == 4):
        print("awesome balak bhai")
print("End of the program")
