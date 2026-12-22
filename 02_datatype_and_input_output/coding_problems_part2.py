# 21. Take your name using input() and print it.
name = input("Enter your name : ")
print("Name = ", name)

# 22. Take your age using input() and print its type.
age = input("Enter your age : ")
print(type(age))

# 23. Take your age using input(), convert it to int, and print its type.
age = int(input("Enter your age : "))
print(type(age))

# 24. Take a decimal number using input(), convert it to float, and print it.
price = float(input("Enter product price : "))
print("Price = ", price)

# 25. Take two integer inputs and print them.
n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))
print("First number = ", n1)
print("Second number = ", n2)

# 26. Take two integer inputs and display their sum.
n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))
print("Sum = ", (n1 + n2))

# 27. Take your name and city as input and display them.
name = input("Enter your name : ")
city = input("Enter your city name : ")
print("Name = ", name)
print("City = ", city)

# 28. Take a float value as input and print its value and type after conversion.
height = float(input("Enter your height : "))
print(height)
print(type(height))

# 29. Take a number as input and convert it to string.
num = int(input("Enter any number : "))
num = str(num)
print(num)

# 30. Take a boolean value by assigning True or False and print its type.
is_student = True
print(type(is_student))

# 31. Create an integer, float, string, boolean, and None variable. Print all their types.
num = int(input("Enter any number : "))
price = float(input("Enter price here : "))
address = input("Enter your address here : ")
is_employee = False
selected_category = None
print(type(num))
print(type(price))
print(type(address))
print(type(is_employee))
print(type(selected_category))

# 32. Demonstrate implicit conversion by adding an int and float.
num1 = int(input("Enter first number : "))
num2 = float(input("Enter second number : "))
print(num1 + num2)

# 33. Create a string containing digits. Convert it to int and then to float.
number = "12345"
num = int(number)
n1 = float(num)
print(n1)

# 34. Take a number as input and convert it into float.
number = float(input("Enter any number : "))
print("Float Number = ", number)

# 35. Take a decimal number as input and convert it into int.
number = float(input("Enter any number : "))
number = int(number)
print("Number = ", number)

# 36. Display memory IDs of int, float, str, and bool variables.
num = int(input("Enter any number : "))
price = float(input("Enter price here : "))
address = input("Enter your address here : ")
is_employee = False
print(id(num))
print(id(price))
print(id(address))
print(id(is_employee))

# 37. Create two variables with the same string value and print their IDs.
user_1 = "Ashok"
user_2 = user_1
print("User 1 ID = ", id(user_1))
print("User 2 ID = ", id(user_2))

# 38. Create a variable containing None and print its value, type, and ID.
student_grade = None
print("Student Grade = ", student_grade)
print(id(student_grade), type(student_grade))

# 39. Take your name, age, and city using input() and display all information.
name = input("Enter your name : ")
age = int(input("Enter your age : "))
city = input("Enter your city name : ")
print("Name = ", name)
print("Age  = ", age)
print("City = ", city)

# 40. Take an integer and a float as input. Print both values and their data types.
num = int(input("Enter number here : "))
price = float(input("Enter price : "))
print(num, type(num))
print(price, type(price))
