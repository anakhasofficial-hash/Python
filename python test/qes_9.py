#wap to print the characters of a string in even positions. >>>      name= "python"    o/p = y h n

name = "python"

for i in name:

    if name.index(i) % 2 != 0:

        print(i,end=" ")