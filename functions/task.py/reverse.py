"""
Create reverse(text).
Sample Input: reverse('Python')
Expected Output: nohtyP

"""

def reverse(text):

    for i in str(text):

        print(text[::-1])

        break

reverse("Python")
