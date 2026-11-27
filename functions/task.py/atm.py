"""
Create withdraw(balance,amount).
Sample Input: withdraw(5000,1200)
Expected Output: 3800

"""
def withdraw(balance,amount):

    balance_amount = balance - amount

    print(balance_amount)

    if amount > balance:

        print("invalid amount")


withdraw(5000,1200)