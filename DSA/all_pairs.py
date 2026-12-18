
def allPairsSum(arr,target):
   pairs=[]
   for i in range(len(arr)):
      for j in range(i+1,len(arr)):
         if arr[i]+arr[j]==target:
            s=(arr[i],arr[j])
            if s not in pairs:
               pairs.append(s)
   return pairs

arr=[4,1,3,5,6,2,5]
print(allPairsSum(arr,6))