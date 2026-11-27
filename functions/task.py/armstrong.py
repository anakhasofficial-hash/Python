"""
Create armstrong(n).
Sample Input: armstrong(153)
Expected Output: Armstrong

"""

def armstrong(n):
    num = n
    length = len(str(n))
    total = 0

    while n > 0:
        digit = n % 10
        total += digit ** length
        n //= 10

    print("Armstrong" if total == num else "Not Armstrong")


armstrong(153)
