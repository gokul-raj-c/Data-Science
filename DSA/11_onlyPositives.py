# onlyPositives
# Give back a new list containing only the numbers bigger than 0.
# Try it: onlyPositives([-3, 5, 0, 8, -1]) → [5, 8]

def onlyPositives(arr):
    new_list=[]
    for i in arr:
        if i>0:
            new_list.append(i)
    return new_list

arr=[-3, 5, 0, 8, -1]
print(onlyPositives(arr))