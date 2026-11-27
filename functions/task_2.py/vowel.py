# Count Vowels (Programming->3)

def count_vowels(s):

    vowels = "aeiouAEIOU"

    count = 0

    for i in s:

        if i in vowels:

             count += 1

    return count

print(count_vowels("Programming"))
