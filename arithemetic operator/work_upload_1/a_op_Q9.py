# Q9

# swaping numbers with arithemetic operators without third variables

a = int(input("enter the number a : "))

b = int(input("enter number b : "))

a = a + b   

b = a - b    

a = a - b

print("after swaping")

print(f"a = {a}")

print(f"b = {b}")

# using a third value

num_1 = 10

num_2 = 20

print(f"values before swaping num_1 is {num_1} and num_2 is {num_2}")

temp = num_1

num_1 = num_2

num_2 = temp

print(f"values after swaping num_1 is {num_1} and num_2 is {num_2}")

# just swaping

num_1 = 10

num_2 = 20

print(f"values before swaping num_1 is {num_1} and num_2 is {num_2}")

num_1,num_2 = num_2,num_1

print(f"values after swaping num_1 is {num_1} and num_2 is {num_2}")



a = 10

b = 20

b = b - a

a = a + b

print(a)

print(b)

a = 10

b = 20

b = a * b

a = b // a

b = b // a

print(a)

print(b)


