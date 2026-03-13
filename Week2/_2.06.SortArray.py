def inputArray():
    array = []
    
    return list(map(int, input().strip().split()))
    
def sort_array(array):
    r = []
    
    return sorted(array)
    
def printArray(r):
    for i in r:
        print(i, end=" ")

arr = inputArray()
r = sort_array(arr)
printArray(r)