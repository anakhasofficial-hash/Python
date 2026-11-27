"""
count vowels and consonents in a string
"""

string = "python"

count_vowel = 0

count_consonent = 0

vowels = "aeiouAEIOU"

for i in string:

    if i in vowels:

        count_vowel += 1

    else:

        count_consonent += 1

print("consonents = ", count_consonent,"vowels = ",count_vowel)

nums = [1,2,3]
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        print(nums[i], nums[j])


s1 = "hello"
s2 = "world"
print(set(s1) & set(s2))

