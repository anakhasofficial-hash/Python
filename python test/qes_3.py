#Write a Python program that takes a string input from the user."hellopython"**

# 	Find the first occurrence of the character 'o' in the string.**

# 	Swap all characters before this first occurrence of 'o' in pairs.**

# 	Leave the rest of the string unchanged.**    

#         "llehopython"**

string = "hellopython"

ch = "o"

index = string.index(ch)

print(index)

new = ""

new += string[:index][::-1] + string[index:]

print (new)
