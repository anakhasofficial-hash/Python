# create class and method 

# accept a number and print(prime/not)
# accept a string and convert it into uppercase()
# accept a number and print (armstrong/not)

class Num():

    def method_1(self,num_1):

        for i in range(2,num_1):

            if num_1 % i == 0:

                print("not prime")

                break

        else:

            print("prime")

    def method_2(self,string):

        print(string.upper())

    def method_3(self,numb):

        length = len(str(numb))

        total = 0

        for i in str(numb):

            total += int(i) ** length

        print(f"armstrong "if numb == total else "not armstrong")

obj_1 = Num()

obj_1.method_1(11)

obj_1.method_2("hello")

obj_1.method_3(153)
            
