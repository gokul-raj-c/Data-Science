# findMin
# Find the smallest number in the list and give it back.
# Try it: findMin([3, 91, 7, 45, 12]) → 3

def findMin(arr):
    minn=float('inf')
    for i in arr:
        if i<minn:
            minn=i
    return minn

arr=[3, 91, 7, 45, 12]
print(findMin(arr))