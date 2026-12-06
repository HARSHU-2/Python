# Question 8 – Thread Synchronization using Lock
# Write a Python program that:
# 1. Imports the threading module.
# 2. Creates a shared variable count = 0.
# 3. Creates a Lock using threading.Lock().
# 4. Defines a function increment() that:
#    - Acquires the lock.
#    - Increments count by 1.
#    - Releases the lock.
# 5. Creates two threads that execute increment() 1000 times each.
# 6. Starts both threads and uses join().
# 7. Prints the final value of count.
import threading

count = 0

lock = threading.Lock()


def increment():
    global count

    for i in range(1000):
        lock.acquire()
        count = count + 1
        lock.release()


t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final count:", count)
