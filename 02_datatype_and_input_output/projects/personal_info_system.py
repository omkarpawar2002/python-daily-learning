"""

Project 1 : PERSONAL INFORMATION SYSTEM

Store and display:

- Name
- Age
- City
- Mobile Number
- Height

Requirements:
1. Use appropriate data types.
2. Print all information.
3. Print type of every variable.
4. Use one constant.
5. Begin with a documentation string.

"""

"""
    Project : 
            Building A Personal Information System Project
"""
print("===============================================")
print("         PERSONAL INFORMATION SYSTEM")
print("===============================================")

name = input("Enter your name : ")
age = int(input("Enter your age : "))
city = input("Enter city name : ")
mobile_number = input("Enter mobile number : ")
height = float(input("Enter your height : "))
BANK_ACCOUNT_NUMBER = 123412341234
print()

print("Name          : ", name)
print("Age           : ", age)
print("City          : ", city)
print("Mobile Number : ", mobile_number)
print("Height        : ", height, "Inch")
print("Bank Acc No   : ", BANK_ACCOUNT_NUMBER)

print()

print("Name          : ", type(name))
print("Age           : ", type(age))
print("City          : ", type(city))
print("Mobile Number : ", type(mobile_number))
print("Height        : ", type(height))
print("Bank Acc No   : ", type(BANK_ACCOUNT_NUMBER))

print("===============================================")
