# multiplyAll
# Multiply all the numbers in the list together and give back the result.
# Try it: multiplyAll([2, 3, 4]) → 24

def multiplyAll(arr):
    m=1
    for i in arr:
        m*=i
    return m

arr=[2, 3, 4]
print(multiplyAll(arr))