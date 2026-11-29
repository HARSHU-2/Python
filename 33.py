# Thread synchronization and lock
import threading

lock = threading.Lock()


def display():
    lock.acquire()

    try:
        print("Thread is executing")

    finally:
        lock.release()


t1 = threading.Thread(target=display)
t2 = threading.Thread(target=display)

t1.start()
t2.start()

t1.join()
t2.join()

print("Program completed")
