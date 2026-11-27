"""
 Print characters at odd index positions.
"""

charector = "programming"

new = ""

for i in range(len(charector)):

    if i % 2 != 0:

        print(charector[i],end = "") 