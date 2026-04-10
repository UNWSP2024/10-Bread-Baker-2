# Name: Ariana Fafach
# Date: 4/9/2026
# Title: Program #1: Example from Programiz


class Student:
    # Define function that checks if the student passes:
    def check_pass_fail(self):
        # Return True if the student passes:
        if self.marks >= 40:
            return True
        # Return False if the student fails:
        else:
            return False
    
    def __init__(self, name, marks):
        self.name = name
        self. marks = marks
    

student1 = Student("Harry", 85)
student2 = Student("Janet", 30)

print(student1.name)
print(student1.marks)
print(student2.name)
print(student2.marks)
