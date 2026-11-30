# Question 10 – Asyncio
# Write a Python program that:
# 1. Imports the asyncio module.
# 2. Creates two asynchronous functions: task1() and task2().
# 3. Use asyncio.sleep(2) in task1().
# 4. Use asyncio.sleep(1) in task2().
# 5. Use asyncio.gather() to execute both tasks.
# 6. Use asyncio.run() to execute the main function.

import asyncio


async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")


async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 completed")


async def main():
    await asyncio.gather(task1(), task2())


asyncio.run(main())
