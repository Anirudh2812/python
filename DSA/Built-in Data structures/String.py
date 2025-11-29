#String
'''
Immutable, Ordered, Duplicates allowed, String only data type
'''
string = "I like pizza"

'''Case Changing'''
#To make all the letters into uppercase
print(string.upper())
#To make all characters into lowercase
print(string.lower())
#To capitalize first letter of every word
print(string.title())
#To capitalise first letter of every sentence
print(string.capitalize())
#To make alternate upper and lower cases in a given string
print(string.swapcase())


'''Searching'''
s = "banana"
print(s.find("a")) #Returns first Index of a
print(s.rfind("a")) #Returns last Index of a
print(s.index("n")) #Returns and error if the character is not present
print(s.count("a")) #Returns number of times a character appears in the string

'''Validation'''#Boolean Checks
s1 = "Web3 page"
print(s1.isalnum()) #Checks if the string is alpha numeric
print(s1.isalpha()) #Checks if the string only has characters
print(s1.isdigit()) #checks if the string is a number
print(s1.isupper()) #Checks if the string is uppercase
print(s1.islower()) #Checks if the string is lowercase
print(s1.isspace()) #Checks if the string has space 

'''Formatting/Stripping'''
t = "hello world"
print(t.strip()) #Strips the string
print(t.lstrip()) #Strips the left side of the string
print(t.rstrip()) #Strips right part of the string
print(string.replace("I", "We")) #Replaces characters in a string with other characters
print(string.split(" ")) #Splits the string where ever there is a space
print("-".join(["This","is","a","test"])) #Joins all the strings with -
print(string.zfill(15)) #fills a string until certain characters
print("which".center(10,"*")) #Centers a string with given character at the ends

'''Prefix/Suffix/Concat'''
print(string.startswith("I"))
print(string.endswith("zza"))
print(string + " & " + s)