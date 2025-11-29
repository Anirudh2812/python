#List
'''
Mutable, ordered, allows duplicates, allows Mixed Data types
'''
#Empty List
x=[]
#List with initial values
y=[1,2,3,4,5]
#List with mixed types 
z=[1,"apple", 9.8, True]
'''List methods'''
l1 = [1,13,24,2,65,74]
#Adding an element to List
l1.append(8)
#Changing the value at certain index
l1[2] = 44
#Removing an element from the List
l1.remove(13)
#Sorting the List in ascending order
l1.sort()
#Sorting the List in descending order
l1.sort(reverse=True)
#Printing the first elementin in a List
print(f"First element of List l1 is: {l1[0]}.")
#Printing two or more values from a list:
print(f"Second and third elements of list are: {l1[1:2]}")
print(f"The first five elements of list are: {l1[:5]}")
print(f"The last three elements of the list are: {l1[-3:]}")
#Assigning a values of the List to a new List
l2 = l1[:3]
print(f"The new list l2 is: {l2}")


