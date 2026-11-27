# create class charecter and methods

# method1 accept the string and return each charecter with its count
# method2 accept the string and return the string with unique charecters(remove duplicates)


class Text():

    def method_1(self,word):

        return{i:word.count(i) for i in word}
        
    def method_2(self,word):
            
        return set(word)

obj1 = Text()

print(obj1.method_1("communication"))

print(obj1.method_2("programming"))