# squareEach
# Give back a new list where every number has been multiplied by itself.
# Try it: squareEach([1, 2, 3, 4]) → [1, 4, 9, 16]

def squareEach(arr):
    new_list=[]
    for i in arr:
        new_list.append(i**2)
    return new_list

arr=[1, 2, 3, 4]
print(squareEach(arr))