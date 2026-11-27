# count uppercase/lowercase/digits input: Python123ABC  output: U = 4 L= 5 D= 3


text = "Python123ABC"

count_u = 0

count_l = 0

count_d = 0

for i in text:

    if i.isupper():

        count_u += 1

    elif i.islower():

        count_l += 1

    elif i.isdigit():

        count_d += 1

print(f"U={count_u} L={count_l} D={count_d}")
