# Multithreading usinf sleep method
import threading
import time


def display():
    for i in range(1, 4):
        print(i)
        time.sleep(1)


t1 = threading.Thread(target=display)
t1.start()
