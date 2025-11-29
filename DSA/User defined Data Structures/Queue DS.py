#Queue
'''
FIFO order is followed
Basic operations are:
1. Enqueue
2. Dequeue
3. Peek
4. isempty
5. Size
'''
import sys
import time
import itertools

Queue = []

while True:
    print("""
        Choose from below Options:
          1. Enqueue an Element
          2. Dequeue an Element
          3. Peek the top Element 
          4. Check if the Queue is empty 
          5. Check the size of Queue
          6. Exit Menu
        """)
    
    choice = input("Enter your Choice: ")

    match choice: 
        case "1":
            elem = input("\nEnter the element you want to Enqueu: \n")
            Queue.append(elem)
            print(f"The new Queue is: {Queue}")
        case "2": 
            if not Queue: 
                print("The Queue is currently EMPTY. Please enter an element first")
            else: 
                Queue.remove(Queue[0])
                print(f"The new Queue is: {Queue}")
        case "3":
            if not Queue:
                print("The Queue is currently EMPTY. Please enter an element into the Queue")
            else:
                print(f"The first element of Queue is: {Queue[0]}")
        case "4":
            if not Queue:
                print("The Queue is EMPTY")
            else:
                print(f"The Queue is not EMPTY and has {len(Queue)} element")
        case "5":
            print(f"The length of Queue is: {len(Queue)}")
        case "6":
            spinner = itertools.cycle(['--  Loading.',' \\  Loading..',' |  Loading...',' /  Loading....'])
            for _ in range(10):
                sys.stdout.write('\r' + next(spinner))
                sys.stdout.flush()
                time.sleep(0.5)
            sys.stdout.write("I don't use Arch btw. Thanks for choosing byee\n")
            break
 

