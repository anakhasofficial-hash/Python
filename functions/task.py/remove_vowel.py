"""
Create remove_vowels(text).
Sample Input: remove_vowels('Education')
Expected Output: dctn

"""

def remove_vowels(text):

    vowel = "aeiouAEIOU"

    new = ""

    for i in str(text):

        if i not in vowel:

            new += i

    print(new)


remove_vowels("Education")