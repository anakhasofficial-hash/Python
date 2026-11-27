"""
Create login(username,password).
Sample Input: login('admin','1234')
Expected Output: Login Successful

"""

def login(username,password):

    if username == "admin" and password == 1234:

        print("login successful")

    elif username != "admin" and  password == 1234:

        print ("invalid username")

    elif username == "admin" and  password != 1234:

        print("incorrect password")

    else:

        print("can't login")

login("admin",1234)

    