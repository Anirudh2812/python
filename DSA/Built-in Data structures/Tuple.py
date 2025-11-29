#Tuple
'''
Immutable, Ordered, Allows Duplicates, Mixed Data types
'''
#Creating a Tuple
t1 = (12,16,15,16,13,14,15,14,16,14,17,12)
t2 = tuple([4,5,6,7])
#To count the number of time an element appears in a tuple
print(f"The count of element 16 in tuple t1 is: {t1.count(16)}")
#To return the index of element (returns first index if duplicate exists)
print(f"The index of element 17 in tuple t1 is: {t1.index(17)}")
#To return the element in the tuple at specific index
print(f"The first element in tuple t1 is: {t1[0]}")
#To return an element in tuple from reverse order (backside)
print(f"The last third element in tuple t1 is: {t1[-3]}")
#To get the length of a tuple
print(f"The length of tuple t1 is: {len(t1)}")
#To get the sum of a tuple (doesn't work with mixed data types)
print(f"The sum of tuple t1 is: {sum(t1)}")
#To get the maximum value of element in a tuple
print(f"The maximum value in the tuple t1 is: {max(t1)}")
#To check if an element is present in a tuple
print(f"Check if 6 is an element in tuple t2: {6 in t2}")
#To make a new tuple
t3 = t1+t2
print(f"To combine two tuples and make a new tuple t3 whose values is: {t3}")