# positionOf
# Takes a list and a value. Give back the position where that value first appears. Positions start at 0. If the value
# isn't in the list at all, give back -1 .
# Try it: positionOf([9, 4, 7, 4], 4) → 1

def positionOf(arr,val):
    n=len(arr)
    for i in range(n):
        if val==arr[i]:
            return i
    return -1

arr=[9, 4, 7, 4]
print(positionOf(arr,4))
