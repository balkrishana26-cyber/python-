import time
import asyncio

async def water_reminder():
    while True:
        print("Water reminder notification sent")
        await asyncio.sleep(2)  # Sleep for 2 hours
        break

async def food_reminder():
    while True:
        print("Food reminder notification sent")
        await asyncio.sleep(3)  # Sleep for 3 hours
        break

async def sleep_remainder():
    while True:
        print("Sleep reminder notification sent")
        await asyncio.sleep(4)  # Sleep for 4 hours
        break

async def main():
    l = await asyncio.gather(
        water_reminder(),
        food_reminder(),
        sleep_remainder()
    
    )
    print(l)

if __name__ == "__main__":
    asyncio.run(main())