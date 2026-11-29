# Bank Withdrawal System

# Write a Python program that:
# 1. Stores account balance as ₹10,000.
# 2. Accepts a withdrawal amount.
# 3. Uses raise if the withdrawal amount is greater than the balance.
# 4. Uses except to handle the error.
# 5. Displays the remaining balance if successful.
# 6. Uses finally to print "Transaction completed".
balance = 10000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount > balance:
        raise ValueError("Insufficient balance")

    balance = balance - amount

    print("Remaining Balance:", balance)

except ValueError as e:
    print("Error:", e)

finally:
    print("Transaction completed")
