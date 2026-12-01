# Question 5 – Bank Withdrawal (Exception Handling)
# Create a bank withdrawal program.
# Requirements:
# 1. Initial balance = 10000.
# 2. Accept withdrawal amount.
# 3. Raise an exception if withdrawal exceeds balance.
# 4. Handle the exception using except.
# 5. Use finally to print transaction completed.
balance = 10000

try:
    amount = int(input("Enter withdrawal amount:"))

    if amount > balance:
        raise ValueError("Insufficient Balance")

    balance = balance - amount
    print("Remaining Balance: ", balance)

except ValueError as e:
    print("Error:", e)

finally:
    print("Transaction completed")
