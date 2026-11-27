#  CHATBOX
#  -------

bot = 'Alex'
print(f'Hello! My name is {bot}.How can I help you today?')

while True:
    user = input('You : ').lower().strip()

    if user in ['hello','hi']:
        print(f'{bot}: Hi! What can i help you? ')
    elif user in ["bye", "exit", "quit"]:
        print(f"{bot}: Goodbye! Have a great day!")
        break
    elif user in ['+','add']:
        print(f'{bot}: Sure! Let\'s do some addition! Please enter two numbers.')
        try:
            num1 = float(input('Enter first number: '))
            num2 = float(input('Enter second number: '))
            print(f'{bot}: The sum is {num1 + num2}')
        except ValueError :
            print(f'{bot}: Oops! It dosen\'nt seem like a valid number.Try again!')
    elif user in ['-','substract']:
        print(f'{bot}: ok let\'s do some substraction! Please insert two numbers.')
        try:
            num3 = float(input('Enter first number: '))
            num4 = float(input('Enter second number: '))
            print(f'{bot}: The difference is {num3 - num4}')
        except ValueError :
            print(f'{bot}: Oops! It dosen\'nt seem like a valid number.Try again!')
    elif user in ['*','multiply']:
        print(f'{bot}: Sure! Let\'s do some multiplication! Please enter two numbers.')
        try:
            num5 = float(input('Enter first number: '))
            num6 = float(input('Enter second number: '))
            print(f'{bot}: The product is {num5 * num6}')
        except ValueError :
            print(f'{bot}: Oops! It dosen\'nt seem like a valid number.Try again!')
    elif user in ['/','divide']:
        print(f'{bot}: Sure! Let\'s do some division! Please enter two numbers.')
        try:
            num7 = float(input('Enter first number: '))
            num8 = float(input('Enter second number: '))
            if num8 == 0:
                print(f"{bot}: Cannot divide by zero!")
                continue
            print(f'{bot}: The quotient is {num7 / num8}')
        except ValueError :
            print(f'{bot}: Oops! It dosen\'nt seem like a valid number.Try again!')
    else:
        print(f'{bot}: I\'m sorry, I don\'t understand that.Please try again.')
        continue