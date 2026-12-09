def merge_sort(arr):
    
    if len(arr) <= 1:
        return arr

    midd = len(arr) // 2
    
    left_array = arr[:midd]
    right_array = arr[midd:]
    
    merge_sort(left_array)
    merge_sort(right_array)
    
my_array = [10,20,30,40,50,60]

print(merge_sort(my_array))