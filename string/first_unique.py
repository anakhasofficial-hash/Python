# wap to get the first unique cherecters (charecters appears only one time ) in the string

text = "programming"

new = ""


for i in text:

    if text.count(i)== 1:

        print(i)

        break


# first two charecters
text = "programming" 

count = 0

for i in text:

    if text.count(i)== 1:

        print(i)

        count += 1

    if count == 2:

        break

