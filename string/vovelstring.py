# wap to get the vowels from the string entered by user


text = "programming"
                      # or  text = text.lower()
vowels ="aeiouAEIOU"  #     vowels = "aeiou"

for i in text:

    if i in vowels:

        print(i)


# wap to get the count of vowel

text = "programming"
                    
vowels ="aeiouAEIOU" 

count = 0

for i in text:

    if i in vowels:

        count += 1

print(count)


# wap to get the count of consonent and vowels

text = "programming"
                      
vowels ="aeiouAEIOU"  

count_vowel= 0

count_consonent = 0

for i in text:

    if i in vowels:

        count_vowel += 1

    else:

        count_consonent += 1

print(count_vowel,count_consonent)

