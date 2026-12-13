# 21. Create x and y referring to the same value. Reassign x to another value. Print x, y, id(x), and id(y).
x = 101
y = x
x = "Data"
print(x, id(x))
print(y, id(y))

# 22. Create constants representing maximum score, minimum passing score, and number of months in a year. Print them.
MAXIMUM_SCORE = 100
MINIMUM_SCORE = 20
NUMBER_OF_MONTHS_IN_YEAR = 12
print("Maximum Score =", MAXIMUM_SCORE)
print("Minimum Score =", MINIMUM_SCORE)
print("Number Of Months In Year =", NUMBER_OF_MONTHS_IN_YEAR)

# 23. Rewrite these names into valid Python identifiers: 1student, student name, class, studentMarks, x. Then create variables using the corrected names.
student1 = "Ankit"
student_name = "Neha"
class_number = 111
student_marks = 90
TOTAL_MARKS = 500

# 24. Create variables for city_name, current_temperature, maximum_temperature, and minimum_temperature. Print all values.
city_name = "Banglore"
current_temperature = 27
MAX_TEMPERATURE = 50
MIN_TEMPERATURE = -50
print("City Name :", city_name)
print("Current Temperature :", current_temperature)
print("Maximum Temperature :", MAX_TEMPERATURE)
print("Minimum Temperature :", MIN_TEMPERATURE)

# 25. Create variables for product_name, product_price, product_quantity, and product_code. Print each value and its type.
product_name = "Laptop"
product_price = 80000
product_quantity = 5
product_code = "LAP$INTEL#$"
print("Product Name :", product_name, type(product_name))
print("Product Price :", product_price, type(product_price))
print("Product Quantity :", product_quantity, type(product_quantity))
print("Product Code :", product_code, type(product_code))

# 26. Create variables name, age, roll_number, marks, and city. Print each variable together with its type.
name = "Neha"
age = 25
roll_number = 104
marks = 89
city = "Mumbai"
print("Name :", name, type(name))
print("Age :", age, type(age))
print("Roll number :", roll_number, type(roll_number))
print("Marks :", marks, type(marks))
print("City :", city, type(city))

# 27. Create a variable named data. Assign an integer, string, float, and boolean one after another. After every assignment, print its value and type.
data = 100
print(data, type(data))
data = "Info"
print(data, type(data))
data = 90.90
print(data, type(data))
data = True
print(data, type(data))

# 28. Create a = 50, b = a, and c = b. Print values, types, and IDs for all three variables.
a = 50
b = a
c = b
print(a, type(a), id(a))
print(b, type(b), id(b))
print(c, type(c), id(c))

# 29. Create a and b. Make b refer to the same object as a. Then reassign a to another value. Display both variables afterward.
a = 10
b = a
a = "Welcome"
print(a)
print(b)

# 30. Create a list with three values and assign it to a second variable. Modify the list and print both variables.
li = [10, 20, 30]
new_li = li
li.append(101)
print(li)
print(new_li)

# 31. Create a mutable object and assign it to two variables. Print both IDs, modify the object, and print both IDs again.
li = [10, 20, 30]
new_li = li
print(id(li))
print(id(new_li))
li.append(101)
print(id(li))
print(id(new_li))
print(li)
print(new_li)

# 32. Create an integer and assign its reference to a second variable. Reassign the first variable and print both variables and their IDs.
x = 100
y = x
x = 50
print(x, id(x))
print(y, id(y))

# 33. Write a program that stores employee information using at least five variables and one constant. Follow snake_case naming conventions.
emp_name = "Puja"
emp_id = 1001
emp_sal = 35000
DESIGNATION = "Developer"
emp_dept = "IT"
print("Employee Name       :", emp_name)
print("Employee Id         :", emp_id)
print("Employee Salary     :", emp_sal)
print("Designation         :", DESIGNATION)
print("Employee Department :", emp_dept)

"""
34. Rewrite the following according to PEP 8 naming and spacing rules:
studentName="Alex"
student_age=20
MAXmarks=500
totalMarks=450
Then print the corrected variables.
"""
student_name = "Alex"
student_age = 20
MAX_MARKS = 500
total_marks = 450
print("Student Name :", student_name)
print("Student Age  :", student_age)
print("Max Marks    :", MAX_MARKS)
print("Total Marks  :", total_marks)

# 35. Create a product program that includes:
# - A module-level documentation string
# - At least five appropriately named variables
# - One constant
# - Printing of all information
"""
    Electronics Items Have Discount 90%.
"""
product_name = "Laptop"
product_price = 79999.99
product_quantity = 10
product_code = "LAP@&*"
PRODUCT_BRAND = "HP"
print("Product Name :", product_name)
print("Product Price :", product_price)
print("Product Quantity :", product_quantity)
print("Product Code :", product_code)
print("Product Brand :", PRODUCT_BRAND)

# 36. Create variables containing an integer, string, float, and boolean. Use type() to inspect every variable.
age = 20
print(type(age))
name = "Alkesh"
print(type(name))
price = 999.99
print(type(price))
is_student = False
print(type(is_student))

# 37. Create three variables. Assign one variable to another and the second variable to the third. Print all IDs. Then reassign one variable and print all IDs again.
a, b, c = 1001, 2001, 3001
print(a, b, c)
a = b
b = c
print(id(a), id(b), id(c))
a = 34
print(id(a), id(b), id(c))

# 38. Create a profile using one multiple-assignment statement. Store name, age, city, country, and profession. Print the values and their types.
name, age, city, country, profession = (
    "Anuj",
    28,
    "Hydrabad",
    "India",
    "UI/UX Developer",
)
print("Name :", name, type(name))
print("Age  :", age, type(age))
print("City :", city, type(city))
print("Country :", country, type(country))
print("Profession :", profession, type(profession))

# 39. Create two variables containing different numbers. Swap them without creating a third temporary variable.
first_num, second_num = 100, 200
print("First Number :", first_num, "\nSecond Number :", second_num)
first_num, second_num = second_num, first_num
print("First Number :", first_num, "\nSecond Number :", second_num)

# 40. Create variables for:
# - customer's first name
# - customer's account balance
# - customer's account number
# - maximum withdrawal amount
# - minimum account balance
# Use appropriate naming conventions and identify which names should be treated as constants.
first_name = "Aniket"
account_balance = 10000
ACCOUNT_NUMBER = 123412341234
MAXIMUM_WITHDRAWAL_AMT = 20000
MINIMUM_ACCOUNT_BALANCE = 1000
print("Customer First Name       :", first_name)
print("Customer Account Balance  :", account_balance)
print("Customer Account Number   :", ACCOUNT_NUMBER)
print("Maximum Withdrawal Amount :", MAXIMUM_WITHDRAWAL_AMT)
print("Minimum Account Balance   :", MINIMUM_ACCOUNT_BALANCE)
