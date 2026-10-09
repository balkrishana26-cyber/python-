#continue statement
for i in range (12):
    if i == 10:
        print("skip the iteration")
        continue
    print("5 X", i, "=", 5 * i)

#break statement
for i in range (12):
    if i == 10:
        break
    print("5 X", i +1, "=", 5 * (i + 1))

print("gett off from the loop ")

# emmulate do while loop
i = 0
while True:
    print(i)
    i = i + 1
    if (i%100 == 0):
        break
