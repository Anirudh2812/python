#Linked List
'''
Has contigious memory. There are three types of Linked Lists: 
a. Singly Linked List
b. Doubly Linked List
c. Circular Linked List

The Linked List Operations are:
1. Traversal
2. Remove a node 
3. Insert a node
4. Sort
'''
#Single Linked List
import sys
import time
import itertools

I Linked List = []

while True:
    print("""
          Choose from below options:
          1. Traverse the List
          2. Remove the node
          3. Insert a node
          4. Sort the list
          5. Exit Menu
          """)
    
    choice = input("Enter your choice: ")
    
    match choice:
        case "1":

class Node: 
    def __init__(self, data):
        self.data = data
        self.next = None

def traverseandprint(head):
    currentNode = head
    while currentNode:
        print(currentNode.data, end=" -> ")
        currentNode = currentNode.next
    print("Null")

i = input("Enter the number of Nodes for the list: ")
for i in range r:
    node(0+i-(i-1)) = node r
            


