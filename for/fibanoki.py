a = 0
b = 1

print(a,b,end=" ")

for i in range(20):

    c = a + b

    print(c,end = " ")

    b = c

    a = b

#fibanoki recursive function

# def fibonacci(n):
#     if n <= 1:
#         return n

#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(20))