# Solution
class InsufficientFunds(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds("not enough balance")
    return balance - amount


assert withdraw(100, 30) == 70, "a valid withdrawal returns the new balance"

try:
    withdraw(100, 150)
    raised = False
except InsufficientFunds:
    raised = True

assert raised is True, "overdrawing should raise InsufficientFunds"
print("err6 ok")
