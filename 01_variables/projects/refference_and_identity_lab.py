"""

PROJECT 4: REFERENCE AND IDENTITY LAB

Objective:
Understand object references, id(), reassignment, and mutable objects.

Requirements:
1. Create two variables referring to the same integer object.
2. Print:
   - value
   - type
   - id
3. Reassign one variable.
4. Print values and IDs again.
5. Create a mutable object (list).
6. Assign the same list to another variable.
7. Modify the list.
8. Print both variables and their IDs.
9. Add comments explaining what is happening.
10. Begin with a documentation string.

"""

"""
   Project :
         Build A Simple Project Refference And Identity Lab.
"""
print("===========================================")
print("        REFERENCE AND IDENTITY LAB")
print("===========================================")

first_number = 100
second_number = first_number
print("First Number  = ", first_number, type(first_number), id(first_number))
print("Second Number = ", second_number, type(second_number), id(second_number))
first_number = 111
print("First Number  = ", first_number, type(first_number), id(first_number))
print("Second Number = ", second_number, type(second_number), id(second_number))

print()

li = [10, 20, 30, 40, 50]
new_li = li
# Here we created a list and new list also reffered to original one.So any changes in original also reflect in copy list as well.
li.append(101)
print("Original List  = ", li, type(li), id(li))
print("Copy List      = ", new_li, type(new_li), id(new_li))

print("===========================================")
