# define the fonction to get the vowel count in a string

def vowel_count(text):
    count = 0
    vowel = "aeiouAEIOU"

    for i in text:  # i = "p"

        if i in vowel:   # if "python" == "aeiouAEIOU"
            count += 1
    print(count)


vowel_count("python")
