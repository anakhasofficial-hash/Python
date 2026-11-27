"""
Create count_vowels(text).
Sample Input: count_vowels('Education')
Expected Output: 5

"""

def count_vowels(text):

    vowel = "aeiouAEIOU"

    count = 0

    for i in text:

        if i in vowel:

            count += 1

    print(count)


count_vowels("education")
