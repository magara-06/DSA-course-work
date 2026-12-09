def recursion_count(number):
    
    if number == 0:
        return 
    
    print(number)
    
    recursion_count(number - 1)
    
recursion_count(10)