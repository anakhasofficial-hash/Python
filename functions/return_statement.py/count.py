# define a function to get the count oa uppercase letter ,lowercase letter ,digits and special charecters in a string

def count(text):

    count_u = 0

    count_l = 0

    count_d = 0

    count_s = 0

    for i in text:

        if i.isupper():

            count_u += 1

        elif i.islower():

            count_l += 1

        elif i.isdigit():

            count_d += 1

        else:

            count_s += 1

    return(f"{count_u}= uppercase\n{count_l}= lowercase\n{count_d}= digits\n{count_s}=special charecter")

print(count("ProgramMING@123"))