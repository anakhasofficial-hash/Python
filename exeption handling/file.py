

filename = input("enter a file name: ")

try:

    file = open(filename)

    print(file.read())

except FileNotFoundError:

    print("try another file")

print("Thank u")