# I AM NOT DONE

# Define your own exception by subclassing Exception. Usually the body is just
# `pass` — the class name itself carries the meaning:
#
#   class WithdrawalError(Exception):
#       pass
#
# Then raise and catch it exactly like a built-in.
#
# TASK:
#   1. Define a custom exception class named `InsufficientFunds`.
#   2. Define withdraw(balance, amount) that returns balance - amount, but
#      raises InsufficientFunds when amount > balance.

# class InsufficientFunds(Exception):
#     pass
# def withdraw(balance, amount):
#     ...


assert withdraw(100, 30) == 70, "a valid withdrawal returns the new balance"

try:
    withdraw(100, 150)
    raised = False
except InsufficientFunds:
    raised = True

assert raised is True, "overdrawing should raise InsufficientFunds"
print("err6 ok")
