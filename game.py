import random
choices=["snake","water","gun"]
print("Welcome to your in snake gun and water game")
print("hear you have to choose a input as a code when you win you get a one poin other wise lose a one point and if you want you can quit the game")

def check(comp,user):
    if comp == user:
        return 0
    if comp ==0 and user == 1:
        return -1
    if comp == 1 and user == 2:
        return -1
    if comp ==2 and user == 0:
        return -1

    return 1

comp = random.randint(0,2)
user=int(input("o for snake,1 for water and 2 for gun"))

score = check (comp,user)

print("you: ",user)
print("computer :",comp)

if score == 0:
    print ("its draw")
elif score == -1 :
    print("you lose")
else:
    ("you won")