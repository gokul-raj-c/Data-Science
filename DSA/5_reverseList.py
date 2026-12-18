# reverseList
# Give back a new list with the items in backwards order. Leave the original list alone.
# Try it: reverseList([1, 2, 3, 4]) → [4, 3, 2, 1]

def reverseList(arr):
    new_list=[]
    n=len(arr)-1
    for i in range(n,-1,-1):
        new_list.append(arr[i])
    return new_list

arr=[1, 2, 3, 4]
print(reverseList(arr))