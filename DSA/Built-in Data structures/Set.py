#Set
'''
Mutable, Unordered, No Duplicates, Mixed Data types
'''
#Creating an empty Set
s1 = {1,2,3,4,5,6}
s2 = set([1,2,3,4,5,6,7,8]) #using set() constructor
#Adding elements to Set
s1.add(12)
print(f"The new set s1 after adding element 12 is: {s1}")
#Update multiple elements in a Set
s1.update([13,14])
print(f"The new set s1 after updating is: {s1}")
#Removing an item from a set (raises an error if element is missing)
try:
    s1.remove(21)
    print(f"The new set s1 after removing element 21 is: {s1}")
except Exception as e:
    print(e)
#Removing an item without error
s1.discard(2)
print(f"The new set s1 after discaring 2 is: {s1}")
#Union (combines all unique elements into one)
print(f"The union of s1 and s2 set is: {s1.union(s2)}")
#Intersection (combines the common elements in two sets)
print(f"The intersection of set s1 and set s2 is: {s1.intersection(s2)}")
#Difference (shows the elements present in set1 but not in set2)
print(f"The difference between s1 and s2 is: {s1.difference(s2)}")
#Symmetric difference (shows a collection of all unique elements in either set)
print(f"The symmetric difference between s1 and s2 is: {s1.symmetric_difference(s2)}")
#issubset (checks if a set is sub set of another)
print(f"To check if s1 is subset of s2: {s1.issubset(s2)}")
print(f"To check if s2 is a subset of s1: {s2.issubset(s1)}")
#issuperset (checks if one set is a superset of another)
print(f"To check if s1 is superset of s2: {s1.issuperset(s2)}")
print(f"To check if s2 is superset of s1: {s2.issuperset(s2)}")
#isdisjoint(check if two sets have no elements in common)
print(f"To check if s1 is disjoint of s2: {s1.isdisjoint(s2)}")
