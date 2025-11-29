#Stack
'''
Follows LIFO order, 
Basic Operations are:
1.Push
2.Pop
3.Peek
4.isEmpty
5.Size
'''

import sys
import time
import itertools

stack = []

while True:
    print("***--Choose from below options:--***")
    print("1. Push an element")
    print("2. Pop an element")
    print("3. Peek the top element")
    print("4. Check for empty Stack")
    print("5. Check the size of stack")
    print("6. Exit from menu\n")


    choice = input("Enter your choice: ")

    match choice: 
        case "1":
            elem = input("\nPlease enter the element you want to push in stack: ")
            stack.append(elem)
            print(f"The new stack is: {stack}\n")
        case "2":
            if not stack:
                print("\nThe stack doesn't have any elements in it. Please Enter an element in it first.\n")
            else:
                stack.pop()
                print(f"\nThe element has been popped. New stack is: {stack}\n")
        case "3":
            if not stack:
                print("\nplease enter an element in the stack first to peek\n")
            else:
                print(f"\nThe top element of the stack is: {stack[-1]}\n")
        case "4":
            if len(stack)==0:
                print("\nStack is empty")
            else:
                print(f"\nStack is not empty the first element is: {stack[-1]}\n")
        case "5":
            print(f"The size of stack is: {len(stack)}\n")        
        case "6":
            spinner = itertools.cycle(['--  Loading.',' \\  Loading..',' |  Loading...',' /  Loading....'])
            for _ in range(10):
                sys.stdout.write('\r' + next(spinner))
                sys.stdout.flush()
                time.sleep(0.5)
            sys.stdout.write("I don't use Arch btw. Thanks for choosing byee\n")
            break



class stack:
    def __init__(self):
        self.stack = []
    
    def push(self, element):
        self.stack.append(element)
    
    def pop(self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack.pop()
    
    def peek(self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack(-1)
    
    def isEmpty(self):
        if self.isEmpty():
            return len(self.stack) == 0 
    
    def size(self):
        return len(self.stack)
    
    myStack = stack()