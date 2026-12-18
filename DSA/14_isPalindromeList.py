# isPalindromeList
# Give back 
# true if the list reads the same forwards and backwards, otherwise 
# Try it: isPalindromeList([1, 2, 3, 2, 1]) → true

def isPalindromeList(arr):
    i=0
    j=len(arr)-1
    while i<j:
        if arr[i]!=arr[j]:
            return False
        i+=1
        j-=1
    return True

arr=[1, 2, 3, 2, 1]
print(isPalindromeList(arr))