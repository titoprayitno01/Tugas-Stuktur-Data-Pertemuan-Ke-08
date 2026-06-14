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

stack = create_stack()
push(stack, "A")
push(stack, "B")
push(stack, "C")
push(stack, "D")

#stack imPlementation in python using list 
stack = []

#append() function to push element in stack
stack.append('A')
stack.append('B')
stack.append('C')
stack.append('D')
print('initial stack')
print(stack)