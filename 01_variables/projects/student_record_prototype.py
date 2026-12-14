"""

PROJECT 5: STUDENT RECORD PROTOTYPE

Objective:
Build a complete project using all concepts learned today.

Requirements:
1. Begin with a documentation string.
2. Store:
   - student_name
   - student_id
   - age
   - city
   - course_name
   - marks
   - academic_year
   - institution_name
3. Use meaningful variable names.
4. Follow snake_case naming.
5. Create at least three constants.
6. Use multiple assignment at least once.
7. Add useful comments.
8. Print all stored information.
9. Print the type of every value.
10. Use id() with at least two variables.

"""

"""
   Project :
         Build A Simple Student Record Prototype.
"""
print("=============================================")
print("         STUDENT RECORD PROTOTYPE")
print("=============================================")

student_name = "Anuj"
student_id = 101
age, city = 23, "Pune"
# Data Science Course Also Include Other Course Packages
course_name = "Data Science"
marks = 89
academic_year = 2023
institution_name = "NYTP"
COURSE_FEES = 14999
COURSE_DURATION = "6 Months"
COURSE_MENTOR = "Ajay Nerkar"

print("Student Name     : ", student_name, type(student_name), id(student_name))
print("Student Id       : ", student_id, type(student_id), id(student_id))
print("Age              : ", age, type(age))
print("City             : ", city, type(city))
print("course_name      : ", course_name, type(course_name))
print("marks            : ", marks, type(marks))
print("academic_year    : ", academic_year, type(academic_year))
print("institution_name : ", institution_name, type(institution_name))
print("COURSE_FEES      : ", COURSE_FEES, type(COURSE_FEES))
print("COURSE_DURATION  : ", COURSE_DURATION, type(COURSE_DURATION))
print("COURSE_MENTOR    : ", COURSE_MENTOR, type(COURSE_MENTOR))

print("=============================================")
