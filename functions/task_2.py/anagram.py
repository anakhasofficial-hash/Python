"""
a word oe phase formed by rearranging the letters of another word or phase , typically using all the original letters 
exactly once.
"""
# imp

#def anagram_check(text_1,text_2):

    #if len(text_1) == len(text_2):

    #    for i in text_1:

    #        if text_1.count(i) != text_2.count(i):

    #            return "not anagram"
                
    #            break

    #    else:

    #        return "anagram"
        
    #else:

    #    return "not anagram"
    
#print(anagram_check("silent","listen"))

text_1 = "listen"

text_2 = "silent"

print("anagram" if sorted(text_1)== sorted(text_2) else "not anagram")