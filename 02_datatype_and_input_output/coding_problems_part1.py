# 1. Create an integer variable and print its value and type.
age = int(input("Enter any integer input : "))
print(age, type(age))

# 2. Create a float variable and print its value and type.
price = float(input("Enter price : "))
print(price, type(price))

# 3. Create a complex number and print its value and type.
data = 1 + 3j
print(data, type(data))

# 4. Create a boolean variable and print its value and type.
is_available = True
print(is_available, type(is_available))

# 5. Create a variable with value None and print its value and type.
selected_user = None
print(selected_user, type(selected_user))

# 6. Create variables of type int, float, bool, and str. Print all variables.
roll_number = int(input("Enter roll number : "))
fees = float(input("Enter your fees : "))
has_aadhar_id = True
name = input("Enter your name : ")
print("Roll Number = ", roll_number)
print("Fees = ", fees)
print("Has Aadhar Id = ", has_aadhar_id)
print("Name = ", name)

# 7. Create an integer variable and convert it to float using explicit conversion.
age = int(input("Enter your age : "))
print(float(age))

# 8. Create a float variable and convert it to int using explicit conversion.
price = float(input("Enter price of product : "))
print(int(price))

# 9. Create an integer variable and convert it to string.
n1 = int(input("Enter any integer input : "))
n1 = str(n1)
print(n1)

# 10. Create a string containing a number and convert it to an integer.
data = input("Enter number : ")
print(int(data))

# 11. Create a string containing a decimal number and convert it to float.
temperature = "67.78"
print(float(temperature))

# 12. Create an integer and a float. Add them and print the result and type.
number1 = int(input("Enter any number : "))
number2 = float(input("Enter any number : "))
print(number1 + number2, type(number1 + number2))

# 13. Create a boolean value and convert it to an integer.
is_available = bool(input("Is Stock Available ? "))
print(int(is_available))

# 14. Create an integer variable and convert it to boolean.
number = int(input("Enter any number : "))
print(bool(number))

# 15. Create a float variable and convert it to string.
salary = float(input("Enter salary : "))
print(str(salary))

# 16. Create a complex number and print its type.
data = 4 - 5j
print(data, type(data))

# 17. Create variables of different data types and print their IDs using id().
num = int(input("Enter any number : "))
print(num, id(num))
sal = float(input("Enter your salary : "))
print(sal, id(sal))
name = input("Enter your name : ")
print(name, id(name))
is_employee = bool(input("Is this employee ? "))
print(is_employee, id(is_employee))

# 18. Create two variables storing the same integer value and print their IDs.
first = second = 100
print(first, id(first))
print(second, id(second))

# 19. Create a variable, print its type, then convert it to another type and print the new type.
data = 45
print(data, type(data))
data = str(data)
print(data, type(data))

# 20. Create variables representing age, height, and name. Print their values and types.
age = int(input("Enter your age : "))
height = float(input("Enter your height : "))
name = input("Enter your name : ")
print("Age    = ", age, type(age))
print("Height = ", height, type(height))
print("Name   = ", name, type(name))
