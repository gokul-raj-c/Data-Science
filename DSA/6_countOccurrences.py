# countOccurrences
# Takes a list and one value. Count how many times that value appears in the list.
# Try it: countOccurrences([5, 3, 5, 7, 5], 5) → 3

def countOccurences(arr,val):
    c=0
    for i in arr:
        if i==val:
            c+=1
    return c

arr=[5, 3, 5, 7, 5]
print(countOccurences(arr,5))
