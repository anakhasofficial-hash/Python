# wap to print all the charecter from the string given

char = "programming"

lis = []

for i in char:

    lis.append(i)

print(lis)

# wap to print all charecter along with their count from the string given

name = "programming"

char_freq = {}

for i in name:

    char_freq[i] = name.count(i)

print(char_freq)

# better

def char_freqency(name):

    frequency = {}

    for i in name:

        frequency[i] = name.count(i)

    return frequency

print(char_freqency("communication"))