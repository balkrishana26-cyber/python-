def func1():
    try:
        l = [1, 2, 3, 4, 5]
        i = int(input("Enter the index of the list: "))
        print(l[i])
        return 1
    except :
        print("some error occurred")
        return 0
    
    finally:
        print("I will be always executed")


    
x = func1()
print(x)



#raise costum error
a = int(input("Enter a value between 5 and 9"))

if a<5 or a>9:
    raise ValueError("The value should be between 5 and 9")


a = int(input("Enter a value between 1 to 10"))

if a<2 or a>9:
    raise ValueError("the value should be between 2 and 10")