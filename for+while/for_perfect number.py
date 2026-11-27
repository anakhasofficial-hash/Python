# sum of proper divisors of a number equal to the number then its a perfect number

# number = 6

# divisors = 1,2,3,6

# proper divisors = 1,2,3


number = int(input("enter a number: "))

sum = 0

for i in range (1,number):

    if number % i == 0:
        
        sum += i

print("perfect number" if sum == number else "not perfect")

# while loop

number = int(input("enter a number: "))

i = 1

sum = 0

while i < number:

    if number % i == 0:
        
        sum += i
          
    i += 1

print("perfect number" if sum == number else "not perfect")
  