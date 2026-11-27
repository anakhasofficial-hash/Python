#  ATM
#  ----

# options
# 
# 1) balance
# 2) deposit
# 3) withdraw
# 4) exit

balance = int(input("enter your balance :"))

print("1) Check balance \n2) Deposit \n3) Withdraw \n4) Exit")

choice = input("enter your choice: ")

if choice == "1":

    print(f"your available balance is {balance}")

elif choice == "2" :

    deposit_amount = int(input("enter the deposit amount: "))

    balance += deposit_amount 

    print(f"your available balance is {balance}")

elif choice == "3" :
    
    withdrawal_amount = int(input("enter withdrawal amount: "))

    if withdrawal_amount > balance:

        print("insufficent balance")

    else:
        balance -= withdrawal_amount
        
        print("your transaction has been successful and your availabe balance is:",balance)

elif choice == "4":

    print("Thank you")

else:
    print("invalid input")



