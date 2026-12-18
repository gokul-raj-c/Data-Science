# pairSum
# Takes a list and a target number. Find the first two positions whose numbers add up to the target. Give back
# those two positions as a list. If no two numbers work, give back an empty list.
# Try it: pairSum([2, 7, 11, 15], 9) → [0, 1] (because 2 + 7 = 9)

def pairSum(arr,val):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]+arr[j]==val:
                return [i,j]
    return []

arr=[2, 7, 11, 15]
print(pairSum(arr,9))