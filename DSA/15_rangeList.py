# rangeList
# Takes a start number and an end number. Give back a list of every whole number from start to end, including
# both ends. If start is bigger than end, give back an empty list.
# Try it: rangeList(3, 8) → [3, 4, 5, 6, 7, 8]

def rangeList(i,j):
    new_list=[]
    for x in range(i,j+1):
        new_list.append(x)
    return new_list

print(rangeList(3, 8))