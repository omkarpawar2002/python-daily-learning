"""

PROJECT 2: STUDENT PROFILE SYSTEM

Objective:
Create a small student information system :

Requirements:
1. Begin with a documentation string.
2. Store:
   - student_name
   - age
   - roll_number
   - city
   - course_name
   - marks
3. Use multiple assignment at least once.
4. Create at least two constants.
5. Print all information.
6. Print the type of each value.
7. Follow PEP 8 naming conventions.
8. Add useful comments.

"""

"""
   Project :
         Build A Simple Student Profile System
"""
print("============================================")
print("           STUDENT PROFILE SYSTEM")
print("============================================")
student_name, age = "Nitin", 26
roll_number = 1001
city = "Mumbai"
course_name = "Python Full Stack"
marks = 89
# Maximum Marks
MAX_MARKS = 100
# Course Fees After Discount
COURSE_FEES = 35000

print("Student Name  :", student_name)
print("Age           :", age)
print("Roll Number   :", roll_number)
print("City          :", city)
print("Course Name   :", course_name)
print("Marks         :", marks)
print("Maximum Marks :", MAX_MARKS)
print("Course Fees   :", COURSE_FEES)

print()

print("Student Name  :", type(student_name))
print("Age           :", type(age))
print("Roll Number   :", type(roll_number))
print("City          :", type(city))
print("Course Name   :", type(course_name))
print("Marks         :", type(marks))
print("Maximum Marks :", type(MAX_MARKS))
print("Course Fees   :", type(COURSE_FEES))
print("============================================")
