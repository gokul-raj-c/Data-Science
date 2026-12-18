# bubbleSort
# Put the numbers in order, smallest to biggest, using one loop inside another. Compare each pair of
# neighbours and swap them when they're the wrong way round.
# Try it: bubbleSort([5, 2, 9, 1, 7]) → [1, 2, 5, 7, 9]

def bubbleSort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp
    return arr

arr=[5, 2, 9, 1, 7]
print(bubbleSort(arr))