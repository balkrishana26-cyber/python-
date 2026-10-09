import time
timestamp = time.strftime('%H,%M,%S')
print (timestamp)
current_time = time.localtime()
hour = current_time.tm_hour

if hour<12:
    print("Good Morning")
elif hour<18:
    print("Good Afternoon")
else:
    print("Good Night")