# mergeAlternate
# Takes two lists. Take one item from the first, then one from the second, then back to the first, and so on.
# When one list runs out, add whatever is left of the other one at the end.
# Try it: mergeAlternate([1, 3, 5], [2, 4, 6, 8, 10]) → [1, 2, 3, 4, 5, 6, 8, 10]

def mergeAlternate(arr1,arr2):
    new_list=[]
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        new_list.append(arr1[i])
        new_list.append(arr2[j])
        i+=1
        j+=1
    while i<len(arr1):
        new_list.append(arr1[i])
        i+=1
    while j<len(arr2):
        new_list.append(arr2[j])
        j+=1
    return new_list

arr1=[1, 3, 5]
arr2=[2, 4, 6, 8, 10]
print(mergeAlternate(arr1,arr2))