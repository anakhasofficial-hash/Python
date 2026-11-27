# define a function to check the given number is strong or not

def is_strong(num):

    sum = 0

    for i in str(num):

        fact = 1

        for j in range (1,int(i)+1):

            fact *= j

        sum += fact

    print(f"strong number" if sum == num else "not strong number")


is_strong(145)