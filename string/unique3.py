# wap to get all the charecter which are appearing more than one time

# rgm

text = "programming"

new = ""


for i in text:

    if i not in new:
        
        if text.count(i) > 1:
            
            new += i

print(new)      