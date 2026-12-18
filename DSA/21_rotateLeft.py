# rotateLeft
# Takes a list and a number k. Move the first k items to the end of the list. k might be bigger than the list is
# long, so handle that too.
# Try it: rotateLeft([1, 2, 3, 4, 5], 2) → [3, 4, 5, 1, 2]

def rotateLeft(arr,val):
    new_list=[]
    if val==0:
        return arr
    val = val % len(arr)
    for i in range(val,len(arr)):
        new_list.append(arr[i])
    for i in range(val):
        new_list.append(arr[i])
    return new_list

arr=[1, 2, 3, 4, 5]
print(rotateLeft(arr,2))