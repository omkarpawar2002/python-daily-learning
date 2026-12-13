# 1. Create a variable named name and assign your name to it. Print the variable.
name = "Arun"
print("Name :", name)

# 2. Create a variable called age and store an integer representing your age. Print the value.
age = 24
print("Age :", age)

# 3. Create variables name, age, and city. Store appropriate values and print all three.
name = "Krishna"
age = 25
city = "Pune"
print("Name :", name)
print("Age :", age)
print("City :", city)

# 4. Create variables for student_name, student_age, and student_marks. Print each variable on a separate line.
student_name = "Neha"
student_age = 19
student_marks = 78
print(
    "Student Name :",
    student_name,
    "\nStudent Age :",
    student_age,
    "\nStudent Marks :",
    student_marks,
)

# 5. Create a variable containing a person's name and use type() to print its type.
person_name = "Keshav"
print(type(person_name))

# 6. Create a variable containing an integer and use type() to inspect it.
student_roll_number = 101
print(type(student_roll_number))

# 7. Create variables name, age, and height. Use type() on all three.
name = "Krishna"
age = 25
city = "Pune"
print("Name :", name, type(name))
print("Age :", age, type(age))
print("City :", city, type(city))

# 8. Create a constant named MAX_SCORE, assign an appropriate value, and print it.
MAX_SCORE = 100
print("Maximum Score :", MAX_SCORE)

# 9. Write a program containing one variable, one useful comment, and one print() statement.
# Maximum Marks 100
MAX_MARKS = 100
print("Maximum Marks :", MAX_MARKS)

# 10. Create a program that begins with a documentation string. Then create at least two variables.
"""
    Student Buy Python Full Stack Course.
    Price is 9999.
"""
course_name = "Python Full Stack"
fees = 9999
print("Course Name :", course_name)
print("Fees :", fees)

# 11. Create first_name and last_name variables. Assign values and print both.
first_name = "Ankit"
last_name = "Tiwari"
print("First Name :", first_name)
print("Last Name :", last_name)

# 12. Create variables for name, age, city, and country using snake_case. Print each variable.
name = "kirti"
age = 23
city = "Mumbai"
country = "India"
print("Name :", name)
print("Age :", age)
print("City :", city)
print("Country :", country)

# 13. Create score = 50, print it, then change the value to 100 and print it again.
score = 50
print("Score :", score)
score = 100
print("Score :", score)

# 14. Create a variable called value. First assign an integer, then assign a string. Use type() after each assignment.
value = 100
print(type(value))
value = "String"
print(type(value))

# 15. Create variables name, age, and city using a single multiple-assignment statement. Print them.
name, age, city = "Aashish", 67, "Pune"
print("Name :", name)
print("Age :", age)
print("City :", city)

# 16. Create x, y, and z and assign the same value to all three using a single assignment statement. Print them.
x = y = z = 100
print(x, y, z)

# 17. Create a = 10 and b = 20. Swap their values using Python's multiple-assignment syntax. Print both.
a, b = 10, 20
print(a, b)
a, b = b, a
print(a, b)

# 18. Create variables a, b, and c with different values. Rotate their values so a receives b's value, b receives c's value, and c receives a's value.
a, b, c = 101, 201, 301
print("a =", a)
print("b =", b)
print("c =", c)
a, b, c = b, c, a
print("a =", a)
print("b =", b)
print("c =", c)

# 19. Create x = 100. Print x, type(x), and id(x).
x = 100
print(x)
print(type(x))
print(id(x))

# 20. Create x = 100 and y = x. Print id(x) and id(y).
x = 100
y = x
print(id(x))
print(id(y))
