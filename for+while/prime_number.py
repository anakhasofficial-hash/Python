# prime
#** imp
# num = int(input("enter a number: "))

# for i in range (2,num):

#     if num % i == 0:

#         print("not prime")

# else:

#     print("prime")

num = int(input("enter a number: "))

while (num <= 1):
     
     num = int(input("enter a number again: "))
     
for i in range (2, num+1):

        if num % i ==0:

            print("not prime")

            break

else:

    print("prime")

     