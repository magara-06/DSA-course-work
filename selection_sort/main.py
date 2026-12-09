def selection_sort(arr):
    arr_length = len(arr)
    
    for i in range(arr_length -1): #iterating through the array, keeping the last element as it is already sorted
        for j in range(i + 1, arr_length):
            if (arr[i] >  arr[j]):
                arr[i], arr[j] = arr[j], arr[i]
                
    return arr

myarray = [1000,200,300,2320,590230]

print(selection_sort(myarray))
                
