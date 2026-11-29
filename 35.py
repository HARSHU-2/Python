# Write a simple Python program with:
# 1. Two asynchronous functions: task1() and task2().
# 2. Use async to define both functions.
# 3. Use await asyncio.sleep(2) in task1() and await asyncio.sleep(1) in task2().
# 4. Use asyncio.gather() to execute both tasks.
# 5. Use asyncio.run() to run the main function.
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
