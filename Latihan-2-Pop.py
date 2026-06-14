#push element in stack imolementation in python

#creating a stack
def create_stack():
    stack = []
    return stack

#creating an empty stack
def check_empty(stack):
    return len(stack) == 0

#adding items into stack
def push(stack, item):
    stack.append(item)
    print("pushed item: " + item)

#removing an item from stack
def pop(stack):
    if check_empty(stack):
        return "stack is empty"
    return stack.pop()

stack = create_stack()
push(stack, "A")
push(stack, "B")
push(stack, "C")
push(stack, "D")
print("popped item: " + pop(stack))
print("stack after popping an item: " + str(stack))

#stack imPlementation in python using list
stack = []

#append() function to push element in stack
stack.append('A')
stack.append('B')
stack.append('C')
stack.append('D')
print('initial stack')
print(stack)

#pop() function to pop element from stack
print('\nElement popped from stack: : ')
print(stack.pop())
print(stack.pop())
print(stack.pop())
print(stack.pop())
print('\nstack after element are popped: ')
print(stack)