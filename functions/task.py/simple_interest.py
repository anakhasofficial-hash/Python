"""
Create interest(p,r,t).
Sample Input: interest(10000,8,2)
Expected Output: 1600

"""

def interest(p,r,t):

    simple_interest = p * r * t // 100

    print(simple_interest)

interest(10000,8,2)