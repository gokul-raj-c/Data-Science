# commonElements
# Takes two lists. Give back the values that appear in both of them. No repeats. Keep the order they appear in
# the first list.
# Try it: commonElements([1, 2, 3, 4, 2], [4, 2, 6]) → [2, 4]

def commonElements(arr1,arr2):
    new_list=[]
    for i in arr1:
        if i in arr2:
            if i not in new_list:
                new_list.append(i)
    return new_list

arr1=[1, 2, 3, 4, 2]
arr2= [4, 2, 6]
print(commonElements(arr1,arr2))