# Multithreading using join method
import threading
import time


def task():
    for i in range(1, 4):
        print(i)
        time.sleep(1)


t1 = threading.Thread(target=task)

t1.start()
t1.join()

print("Main thread completed")
