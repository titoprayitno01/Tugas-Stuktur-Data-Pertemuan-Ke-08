stack = ['Hello World']; #initial stack
print("stack awal :", stack)
stack.append("belajar"); #tambahkan elemen
stack.append("stack"); #tambahkan elemen
print("stack setelah ditambahkan :", stack)

stack.pop(); #hapus elemen terakhir
print("stack setelah elemen terakhir dihapus :", stack)
def new_stack():
    stack = []
    return stack

def empty(stack):
    return len(stack) == 0

def push(stack, value):
    stack.append(value)
    print("push item", value)

def pop(stack):
    if empty(stack):
        return print("item stack kosong")
    print ("hapus item : ", stack.pop())

def size(stack):
    print(len(stack))

def top(stack):
    top = len(stack)-1
    if top < 0:
        print ("Tidak terdefinisi")
    else:
        print(stack[top])

def tampilkan(stack):
    print(stack)

stk = new_stack()
push(stk, 'A')
push(stk,'B')
push(stk,'C')
pop(stk)
pop(stk)
pop(stk)
top(stk)
size(stk)
tampilkan(stk)
