# logical operators

# and
# or

# condition A     condition B     AND      OR

#   true             true        true     true
#   true             false       false    true
#   false            true        false    true
#   false            false       false    false


# get a number from user
# check if the number is divisible by both 5 and 7 if yes print ("yes")
# elif check the number is either divisible by 5 or 7
# else print("thank you")


number = int(input("enter a number:  "))

if number % 5 == 0 and number % 7 == 0:

    print("yes")

elif number % 5 == 0 or number % 7 == 0:

    print(f"{number} is either divisible by 5 or 7 ")

else:
    print("Thank you")

