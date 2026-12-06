import threading
import time
from concurrent.futures import ThreadPoolExecutor
def func(seconds):
    print(f"sleeping for {seconds}  seconds")
    time.sleep(seconds)
    return seconds
def main():
    time1 = time.perf_counter()

    #normal code

    # func(4)
    # func(2)
    # func(1)

    # # same code using threads 

    t1 = threading.Thread(target = func, args = [4])
    t2 = threading.Thread(target = func, args = [2])
    t3 = threading.Thread(target = func, args = [1])

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    time2 = time.perf_counter()
    print(time2 - time1)


def poolingDemo():
    with ThreadPoolExecutor(max_workers=1) as executor:
        # future1 = executor.submit(func, 3)
        # future2 = executor.submit(func, 2)
        # future3 = executor.submit(func, 4)
        # print(future1.result())
        # print(future2.result())
        # print(future3.result())

        l = [2,7,8,5,4]
        results = executor.map(func,l)
        for result in results:
            print(result)

poolingDemo()