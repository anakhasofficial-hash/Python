# Remove digits Input:abc123xyz45 Output:abcxyz

s = "abc123xyz45"

result = ""

for i in s:

    if not i.isdigit():

        result += i
        
print(result)
