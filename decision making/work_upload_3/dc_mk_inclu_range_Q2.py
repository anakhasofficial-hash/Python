# Q2

# atm cash withdrawal system

# withdrawal amount <= 0: invalid amount
# balance = 0 account empty
# withdrawal amt > balance :insufficient balance
# withdrawal amt = balance : acc will become empty
# otherwise: transaction successful

balance = int(input("enter your balance: "))

withdrawal_amount = int(input("enter withdrawal amount : "))

if withdrawal_amount <= 0:
    
    print("invalid amount")

elif balance == 0:

    print("account empty")

elif withdrawal_amount > balance:

    print("insufficient balance")

elif withdrawal_amount == balance:

    print("account will be empty")

else:

    print("transaction successful")

    
