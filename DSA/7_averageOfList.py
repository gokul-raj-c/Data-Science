# averageOfList
# Add up all the numbers, then divide by how many there are. If the list is empty, give back 0.
# Try it: averageOfList([10, 20, 30, 40]) → 25

def averageOfList(arr):
    n=len(arr)
    s=0
    for i in arr:
        s+=i
    return s//n

arr=[10, 20, 30, 40]
print(averageOfList(arr))