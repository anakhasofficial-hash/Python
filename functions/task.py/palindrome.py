"""
Create palindrome(word).
Sample Input: palindrome('madam')
Expected Output: Palindrome

"""

def palindrome(word):

    for i in str(word):

        reverse = (word[::-1])

        if reverse == word:

            print("palindrome")

            break

        else:

            print("not palindrome")

            break

palindrome("madam")