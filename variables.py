'''variables can be assigned with or without casting given below are examples'''
a = 5
b = str("PRIDE")
c = int(9)
d = "Pizza"
print(a,b,c,d)
#the values can later be changed, 
a = "pasta"
print(a)
#getting the type of variable which has been declared
print(type(d))

"""
Rules for Python variables:

A variable name must start with a letter or the underscore character
A variable name cannot start with a number
A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
Variable names are case-sensitive (age, Age and AGE are three different variables)
A variable name cannot be any of the Python keywords.
"""
#Different methods to declare variables

#1.Camel Case
theFirstVariable = 1
#2.Pascal Case
TheFirstVariable = 1
#3.Snake Case 
the_first_variable = 1
print(theFirstVariable,the_first_variable,TheFirstVariable)


'''Assigning Values to variables'''
#Assigning multiple values to different variables
x,y,z=['Apple', 'Banana', 'Orange']
print(x,y,z)
#Assiging one value to multiple variables
xy=yz=zx='Pizza'
#Unpacking a collection 
directions = ['North','East','West','South']
e,f,g,h = directions
print(e,f,g,h)

'''Output Variables'''
str1 = "Python"
str2 = "is"
str3 = "easy"
add = 5

print(str1+str2+str3)
print(str1,str2,str3)
#print(str1+add)
print(str1,add)

'''Global Variables'''
x = "tomato chutney is awesome"
def myfunc():
    print(x)
myfunc()

