# imp
# A pangram is a sentence that contains every single letter of the alphabet at least once.

def pangram(text):

    alpha = "abcdefghijklmnopqrstuvwxyz"

    for i in alpha:

        if i not in text.lower():

            print("not pangram")

            break

    else:

        print("pangram")

pangram("The quick brown fox jump over the lazy dog ")