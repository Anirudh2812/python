#Dictionary
'''
Mutable, Ordered, NO Duplicates (Keys), Mixed Data types
'''
#Empty Dictionary
d1 = {}
#Dictionary with intial values
d2 = {"1":1, "12":2, "14":3, "21":4, "33":5}
print(d2)
#Creating a multi value Dictionary
d3 = {"John": {"Age":27, "Hometown": "Boston"}, "Rebecca": {"Age":31, "Hometown":"Chicago"}}
print(f"John's personal information is: {d3}")
#Appending a Dictionary
d3["Alex"] = {"Age": 23, "Hometown":"California"}
print(f"The appended Dictionary is: {d3}")
#Deleting methods of Dictionary
d4 = d3.popitem() #deletes the last item only 
print(f"The new Dictionary is: {d3}")
#Deleting specific item for a dictionary
d5 = d3.pop("Rebecca")
print(f"The new dictionary is: {d3}")
#Deleting entire dictionary
d6 = d3.clear()
print(f"The new dictionary is: {d3}")
#Sorting a Dictionary by key
my_dict = {'b': 3, 'a': 1, 'c': 2}
sorted_dict = dict(sorted(my_dict.items()))
print(sorted_dict)
#Sorting a Dictionary by value
my_dict = {'apple': 3, 'banana': 1, 'cherry': 2}
sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print(sorted_dict)


