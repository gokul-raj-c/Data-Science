# findMax
# Find the biggest number in the list and give it back. Do it with a loop — no built-in max.
# Try it: findMax([3, 91, 7, 45, 12]) → 91

def findMax(arr):
    maxx=float('-inf')
    for i in arr:
        if i>maxx:
            maxx=i
    return maxx

arr=[3, 91, 7, 45, 12]
print(findMax(arr))