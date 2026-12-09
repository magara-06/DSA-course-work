#create a student registering system
school = ['a','b','c','d','e']

#to add new registration number
def add_new(school, reg_no):
    isnewreg_no = search_student(school, reg_no)
    
    
    if isnewreg_no == 1:
        print("registration number already exists in the list")
    
    else:
        
        school.append(reg_no)
        print(f"{reg_no} added successfully")
    
# display all the registration numbers
def display_reg_no(school):
    for reg_no in school:
        print(reg_no)

#def search for a registration number
def search_student(school, reg_no):
    for i in range(len(school)):
        if school[i] == reg_no:
            print("Reg number found at index ", i)
            return 1
        else :
            return -1

add_new(school, 'f')
add_new(school,"a")
display_reg_no(school)
search_student(school, 'c')
print(search_student(school, 'a'))