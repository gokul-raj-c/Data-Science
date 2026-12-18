# removeDuplicates
# Give back a new list that keeps only the first time each value appears. Keep the original order.
# Try it: removeDuplicates([1, 3, 1, 5, 3, 7]) → [1, 3, 5, 7]

def removeDuplicates(arr):
    new_list=[]
    for i in range(len(arr)):
        f=0
        for j in range(i):
            if arr[j]==arr[i]:
                f=1
        if f==0:
            new_list.append(arr[i])
    return new_list

arr=[1, 3, 1, 5, 3, 7]
print(removeDuplicates(arr))