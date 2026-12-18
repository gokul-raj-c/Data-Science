# countEvens
# Count how many numbers in the list are even. Give back that count.
# Try it: countEvens([1, 2, 3, 4, 5, 6, 7, 8]) → 4

def countEvens(arr):
    c=0
    for i in arr:
        if i%2==0:
            c+=1
    return c

arr=[1, 2, 3, 4, 5, 6, 7, 8]
print(countEvens(arr))