# fibonacciList
# Give back the first n Fibonacci numbers. Start with 0 and 1, then every number after is the two before it
# added together.
# Try it: fibonacciList(8) → [0, 1, 1, 2, 3, 5, 8, 13]

def fibonacciList(num):
    new_list=[]
    if num<=0:
        return new_list
    a,b=0,1
    for i in range(num):
        new_list.append(a)
        a,b=b,a+b
    return new_list

print(fibonacciList(8))