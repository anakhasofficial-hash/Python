"""
Create a variable called num and set the value 
to 50. Ask the user to enter a number. While their guess is not the same as the 
compnum value, tell them if their guess is too low or too 
high and ask them to have another guess. If they enter the same value as 
compnum, display the message “Well done, you took [count] attempts”. 

"""

num = 50

n = int ( input("enter a number: "))

count = 1

while n != 50:

    print("too low" if n <= num else "too high")

    n = int(input("enter a number: "))

    count += 1

print(f"Well done, you took {count} attempts")