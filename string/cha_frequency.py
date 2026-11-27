# get all the charecters in the string along with the frequency (number of times they occured in a string)

"""
p,1
r,2
. .
. .
. .
""" 

text = "programming"

new =""  # if u don't want to repeat the letter

for i in text:

    if i not in new:

        print(i,text.count(i))

        new += i

print(new)


# print p1r2o1g2a1m2i1ni


# concatenate

text = "programming"

new =""  # if u don't want to repeat the letter

for i in text:

    if i not in new:

        new += i + str(text.count(i))

print(new)


