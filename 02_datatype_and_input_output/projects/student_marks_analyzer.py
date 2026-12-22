"""

Project 2 : STUDENT MARKS ANALYZER

Take input for:

- Student Name
- Roll Number
- Marks in Subject 1
- Marks in Subject 2
- Marks in Subject 3

Requirements:
1. Convert marks using explicit conversion.
2. Display all information.
3. Print type of every value.
4. Create one constant for maximum marks.
5. Begin with a documentation string.

"""

"""
    Project : 
            Build A Small Student Marks Analyzer Project For Practice
"""
print("===============================================")
print("           STUDENT MARKS ANALYZER")
print("===============================================")

student_name = input("Enter student name : ")
roll_number = int(input("Enter your roll number : "))
physics = int(input("Enter physics marks : "))
maths = int(input("Enter maths marks : "))
chemistry = int(input("Enter chemistry marks : "))
MAXIMUM_MARKS = 100

print()

print("Student Name    =", student_name)
print("Roll Number     =", roll_number)
print("Physics Marks   =", physics)
print("Maths Marks     =", maths)
print("Chemistry Marks =", chemistry)
print("Maximum Marks   =", MAXIMUM_MARKS)

print()

print("Student Name    =", type(student_name))
print("Roll Number     =", type(roll_number))
print("Physics Marks   =", type(physics))
print("Maths Marks     =", type(maths))
print("Chemistry Marks =", type(chemistry))
print("Maximum Marks   =", type(MAXIMUM_MARKS))

print("===============================================")
