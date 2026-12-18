# secondLargest
# Find the second biggest number. If the same number appears twice, treat it as one value. If there is no second
# biggest, give back -1
# Try it: secondLargest([10, 45, 45, 12, 33]) → 33

def secondLargest(arr):
    large=float('-inf')
    s_large=float('-inf')
    for i in arr:
        if i>large:
            s_large=large
            large=i
        elif i>s_large and i!=large:
            s_large=i
    if s_large==float('-inf'):
        return -1
    else:
        return s_large

arr=[10, 45, 45, 12, 33]
print(secondLargest(arr))