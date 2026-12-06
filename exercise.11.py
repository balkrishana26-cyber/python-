from plyer import notification
import time

while True:
    notification.notify(
        title = "Water Remainder",
        message = "Its time to drink water!stay hydrated",
        app_name = "Water Remainder",
        timeout = 10
    )
    print("Water remainder notification sent")

    time.sleep(2*60*60)


