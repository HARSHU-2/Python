# Question 7 – Multithreading
# Write a Python program that:
# 1. Imports threading and time.
# 2. Creates two functions: task1() and task2().
# 3. Each function prints numbers from 1 to 3.
# 4. Use time.sleep(1) inside both functions.
# 5. Create two threads using threading.Thread().
# 6. Start both threads using start().
# 7. Use join() to wait for both threads to finish.
# 8. Print "Main thread completed" at the end.
import threading
import time


def task1():
    for i in range(1, 4):
        print("Task 1:", i)
        time.sleep(1)


def task2():
    for i in range(1, 4):
        print("Task 2:", i)
        time.sleep(1)


t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread completed")
