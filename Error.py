a = input("Enter the number: ")
print(f"Multiplication table of {a} is")

try:
   for i in range(1,11):
     print(f"{int(a)}x{i} = {int(a)*i}")  
except Exception as e:
   print(e)
print("Some imp line of code")
print("End of the program")

a = int(input("Enter your age :"))
try:
   if a<18:
      print("You are not eligible to vote")
   elif a==18:
      print("Congratulations! You are eligible to vote")
   elif a>70:
      print("You are eligible to vote but you should not vote")
   else:
      print("You are eligible to vote")
except Exception as e:
 print(e)

print("which one are not able to vote they should not do fraud in voting")
print("give your vote to the right candidate")
print("End of the program")
