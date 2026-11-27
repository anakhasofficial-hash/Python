# wap to check a number is divisible by 3 and 5 or not

num = int(input("enter a number: "))

print(f"{num} is divisible by 3 and 5" if num % 3 == 0 and num % 5 == 0 else f"{num} is not divisible by 3 and 5")
      

# wap to check the avg of three num is even or odd

num_1 = int(input("enter a num : "))

num_2 = int(input("enter a num : "))

num_3 = int(input("enter a num : "))

avg = num_1 + num_2 + num_3 / 3

print(f"{avg} is even" if avg % 2 == 0 else f"{avg} is odd")

