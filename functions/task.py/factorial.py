"""
Create factorial(n).
Sample Input: factorial(5)
Expected Output: 120

"""

def factorial(n):

    for i in str(n):

        fact = 1

        for j in range(1,int(n)+1):

            fact *= j

        print(fact)

factorial(5)