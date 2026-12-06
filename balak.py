'''from pathlib import Path

file_path = Path(__file__).parent / "myfile.txt"

with file_path.open("r", encoding="utf-8") as f:
    text = f.read()

print(text)'''

'''from pathlib import Path

file_path = Path(__file__).parent / "myfile.txt"

with file_path.open("a", encoding="utf-8") as f:
    text = f.write(' br why are you so lazy')

print(text)
f.close()'''


'''f= open('myfile.txt','r')
while True:
    line=f.readline()
    if not line:
        break
    print(line)'''

'''f= open('myfile.txt','r')
i=0
while True:
    i=i+1
    line=f.readline()
    if not line:
     break
    m1 = int(line.split(",")[0])
    m2 = int(line.split(",")[1])
    m3 = int(line.split(",")[2])
    print(f"marks of students {i} in math is =:{m1*2}")
    print(f"marks of students {i} in math is =:{m2*2}")
    print(f"marks of students {i} in math is =:{m3*2}")
     
    print(line)

f=open('myfile2.txt','w')
lines = ['line1\n','line2\n','line3\n']
f.writelines(lines)
f.close()'''


'''f=open('file.txt','w')
lines = ['balak is a good boy']
f.writelines(lines)
f.close() '''

'''with open('file.txt','r') as f:
    print(type(f))

    f.seek(10)
    print(f.tell())
    data = f.read(5)
    print(data)

with open('myfile.txt','a') as f:
   text=f.write('this is a new line\n')
print(text)

f= open('myfile.txt','r')
for line in f:
    print(line)'''


'''with open('myfile.txt','r') as f:
    i=0
    for line in f:
        i+=1
        print(f"line {i}: {line}")
    while True: 
        if not line:
            break
    match line:
        case "line 1\n":
            print("this is line 1")
        case "line 2\n":
            print("this is line 2")
        case "line 3\n":
            print("this is line 3")
        case _:
            print("this is not a valid line")'''


with open('myfile.txt','r') as f:
    f.read()
    f.seek(5)
    print(f.tell())
    print(f.seek(10))
    print(f.tell())
