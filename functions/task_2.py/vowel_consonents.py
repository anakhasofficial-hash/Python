# Count vowels/consonants Input: Education Output V = 5 C = 4

s = "Education"

vowels = "aeiouAEIOU"

V = 0

C = 0

for i in s:

        if i in vowels:

            V += 1

        else:

            C += 1

print("V =", V, "C =", C)
