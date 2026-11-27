# Write a function that capitalizes the first and fourth letters of a name

def captalize(text):

    return text[0].upper() + text[1:3] + text[3].upper() + text[4:]

print(captalize("python"))
