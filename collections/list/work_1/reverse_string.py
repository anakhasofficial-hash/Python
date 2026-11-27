"""
Reverse Only the Strings
Reverse only string elements; keep numbers unchanged.
Sample Input: ['python',10,'django',20,'AI']

"""

elements = ['python',10,'django',20,'AI']

for i in elements:

    if type(i) == str:

        print(i[::-1])