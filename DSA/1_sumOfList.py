# sumOfList
# Add up all the numbers in the list and give back the total.
# Try it: sumOfList([4, 8, 15, 16, 23, 42]) → 108

def sumOfList(arr):
    s=0
    for i in arr:
        s+=i
    return s

arr=[4, 8, 15, 16, 23, 42]
print(sumOfList(arr))