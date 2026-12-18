# frequencyTable
# Give back a dictionary (Python) or object (JavaScript) showing how many times each value appears.
# Try it: frequencyTable(["a", "b", "a", "c", "a"]) → { a: 3, b: 1, c: 1 }

def frequencyTable(arr):
    d={}
    for i in arr:
        if i in d:
            d[i]+=1
        else: 
            d[i]=1
    return d

arr=["a", "b", "a", "c", "a"]
print(frequencyTable(arr))