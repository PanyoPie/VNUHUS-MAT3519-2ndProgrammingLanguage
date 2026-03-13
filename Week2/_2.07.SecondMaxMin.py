def input_array():
    array = []
    
    return list(map(int, input().strip().split()))

def find_second_max_min(array):
    array.sort()
    a = array[-2] # second_max
    b = array[1] # second_min
    print(b, a)



array = input_array()
print(find_second_max_min(array))