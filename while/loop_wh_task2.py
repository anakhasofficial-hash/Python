"""
ask the user to enter a number keep asking until they enter the value over 5 and then display 
the messege "the last number you entered was a [number]" and stop the message
"""

n =(int(input(" enter a number: ")))

while n <= 5:

    n = int(input("enter a number: "))

print(f"The last number you entered was a {n}")

