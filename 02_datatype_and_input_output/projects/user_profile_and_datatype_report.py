"""

Project 5 - USER PROFILE AND DATA TYPE REPORT

Take input for:

- Name
- Age
- City
- Favorite Number

Requirements:

1. Convert age to int.
2. Convert favorite number to float.
3. Print all information.
4. Print type of every variable.
5. Print IDs using id().
6. Create at least two constants.
7. Add useful comments.
8. Begin with a documentation string.

"""

"""
    Project :
            Build A Simple Project For User Profile And Data Type Report.
"""
print("===============================================")
print("       USER PROFILE AND DATA TYPE REPORT")
print("===============================================")

name = input("Enter your name : ")
age = int(input("Enter your age : "))
city = input("Enter your city name : ")
favourite_number = float(input("Enter your favourite number : "))
MINIMUM_AGE = 18
COUNTRY_NAME = "India"

print()
# Display Values
print("Name             = ", name)
print("Age              = ", age)
print("City             = ", city)
print("Favourite Number = ", favourite_number)
print("Minimum Age      = ", MINIMUM_AGE)
print("Country Name     = ", COUNTRY_NAME)

print()

# Display Values Types And Id's
print("Name             = ", type(name), id(name))
print("Age              = ", type(age), id(age))
print("City             = ", type(city), id(city))
print("Favourite Number = ", type(favourite_number), id(favourite_number))
print("Minimum Age      = ", type(MINIMUM_AGE))
print("Country Name     = ", type(COUNTRY_NAME))

print("===============================================")
