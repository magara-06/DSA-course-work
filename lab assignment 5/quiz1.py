"""
Write a Python program that stores the following student marks in a list:
67, 45, 82, 71, 56, 90, 38
The program should:
1.
 Display all marks.
2.
 Calculate the average mark.
3.
 Display the highest mark.
4.
 Display the lowest mark.
 
"""
class student:
    def __init__(self, student_marks):
        self.student_marks = student_marks
        
    #display student marks
    def display_marks(self):
        for marks in self.student_marks:
            print(marks)
            
    #calculate the average mark
    def average_mark(self):
        sum = 0
        
        for marks in self.student_marks:
            sum += marks
        
        average = sum / len(self.student_marks)
        print(f'Average mark : {average}')
    
    #display the highest mark
    def highest_mark(self):
        return f'highest score : { max(self.student_marks)}'
    
    #display the lowest mark
    def lowest_mark(self):
        return f'lowest score : { min(self.student_marks)}'
   
student1 = student([67,45,82,71,56,90,38])

student1.display_marks()
student1.average_mark()
print(student1.highest_mark())
print(student1.lowest_mark())