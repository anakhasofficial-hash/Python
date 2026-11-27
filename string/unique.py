# wap to get the unique cherecters (charecters appears only one time ) in the string


text = "programming"

new = ""

count = 0

for i in text:

    if text.count(i)== 1:

        new += i

        count += 1

print(new,count)