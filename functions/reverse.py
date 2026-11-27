# define a function to reverse the number enter by user

def reverse(number):

    reverse = 0
    
    for i in str(number):

        digit = number % 10

        reverse = reverse * 10 + digit

        number = number // 10

    print (reverse)

reverse(123)